"""Portable lab only: a real child handshake and durable operation readback.
Not a Windows service, independent isolation proof, or production executor.
"""
import json
import queue
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path


def child_identity(config, timeout=5):
    # Fixed toy command, no caller-controlled executable or shell.
    code = 'import os,sys,json; print(json.dumps(dict(pid=os.getpid(),config=sys.argv[1])),flush=True)'
    with subprocess.Popen([sys.executable, '-I', '-c', code, config], stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, text=True) as child:
        inbox = queue.Queue()
        threading.Thread(target=lambda: inbox.put(child.stdout.readline()), daemon=True).start()
        try:
            observed = json.loads(inbox.get(timeout=timeout))
            if observed != {'pid': child.pid, 'config': config} or child.wait(timeout=timeout) != 0:
                raise ValueError('child handshake mismatch')
            return observed
        finally:
            if child.poll() is None:
                child.kill()
                child.wait()


def apply_once(db, operation, payload, *, lose_reply=False):
    with sqlite3.connect(db, isolation_level=None, timeout=5) as connection:
        connection.execute('CREATE TABLE IF NOT EXISTS effects (id TEXT PRIMARY KEY, payload TEXT NOT NULL)')
        connection.execute('BEGIN IMMEDIATE')
        try:
            row = connection.execute('SELECT payload FROM effects WHERE id=?', (operation,)).fetchone()
            if row is None:
                connection.execute('INSERT INTO effects VALUES (?,?)', (operation, payload))
            elif row[0] != payload:
                raise ValueError('operation identity conflict')
            connection.commit()
        except BaseException:
            connection.rollback()
            raise
    if lose_reply:
        raise TimeoutError('commit may already exist; reconcile by original ID')
    return operation, payload


class ReferenceTests(unittest.TestCase):
    def test_actual_child_handshake(self):
        self.assertEqual(child_identity('config-a')['config'], 'config-a')
        self.assertEqual(child_identity('config-b')['config'], 'config-b')

    def test_lost_reply_and_readback(self):
        with tempfile.TemporaryDirectory() as directory:
            db = Path(directory) / 'lab.sqlite'
            with self.assertRaises(TimeoutError):
                apply_once(db, 'original', 'payload', lose_reply=True)
            self.assertEqual(apply_once(db, 'original', 'payload'), ('original', 'payload'))
            with self.assertRaises(ValueError):
                apply_once(db, 'original', 'changed')
            with sqlite3.connect(db) as connection:
                self.assertEqual(connection.execute('SELECT * FROM effects').fetchall(), [('original', 'payload')])


if __name__ == '__main__':
    unittest.main()
