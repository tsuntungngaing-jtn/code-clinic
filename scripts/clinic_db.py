#!/usr/bin/env python3
"""Read-only SQLite schema inventory for a trusted consistent offline copy."""
import argparse
import json
from pathlib import Path
import sqlite3
from contextlib import closing

def inspect_db(path, quick_check=False):
    p=Path(path).resolve(strict=True)
    if not p.is_file(): raise ValueError('existing database required')
    # immutable avoids even WAL/SHM writes. This is safe only for an offline
    # immutable consistent snapshot; reject visible sidecars rather than
    # silently ignoring uncheckpointed changes.
    if any(Path(str(p)+s).exists() for s in ('-wal','-shm','-journal')):
        raise ValueError('sidecar present: use a trusted consistent standalone offline snapshot')
    with closing(sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)) as db:
        db.execute('PRAGMA query_only=ON')
        db.execute('PRAGMA trusted_schema=OFF')
        tables=[]
        # Query schema metadata only; never SELECT application data.
        for name,typ,sql in db.execute("SELECT name,type,sql FROM sqlite_schema WHERE name NOT LIKE 'sqlite_%' ORDER BY type,name"):
            item={'name':name,'type':typ,'definition':sql}
            if typ=='table' and not (sql or '').upper().lstrip().startswith('CREATE VIRTUAL TABLE'):
                item['columns']=[list(r) for r in db.execute('SELECT * FROM pragma_table_info(?)',(name,))]
                item['indexes']=[list(r) for r in db.execute('SELECT * FROM pragma_index_list(?)',(name,))]
                item['foreign_keys']=[list(r) for r in db.execute('SELECT * FROM pragma_foreign_key_list(?)',(name,))]
            tables.append(item)
        result={'status':'STATIC_FINDING','path':str(p),'user_version':db.execute('PRAGMA user_version').fetchone()[0],
                'schema_version':db.execute('PRAGMA schema_version').fetchone()[0], 'objects':tables,
                'quick_check':'NOT_RUN','limitations':['Offline immutable snapshot required; do not use against a live database.','No application row reads or business invariant validation. Schema metadata can be sensitive.']}
        if quick_check: result['quick_check']=[r[0] for r in db.execute('PRAGMA quick_check')]
        return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('path');p.add_argument('--quick-check',action='store_true');a=p.parse_args()
    try: result=inspect_db(a.path,a.quick_check)
    except (OSError,ValueError,sqlite3.Error) as e: p.exit(2,f'NOT_RUN: {e}\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if a.quick_check and result['quick_check']!=['ok']: raise SystemExit(1)
if __name__=='__main__': main()
