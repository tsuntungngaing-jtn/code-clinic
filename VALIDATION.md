# Code Clinic v0.4.5 — scope

MBT adds eight self-test methods and one read-only path planner CLI to existing CI. At authoring, exact-head CI is NOT_RUN; consult actual GitHub Actions. No external MBT framework or target-project test executed by this skill update. The source index distinguishes reviewed landing pages from catalog-only references. Tool smoke results and target conformance are separate.

---

# Code Clinic v0.2.0 — verification scope

The v0.1.0 historical validation follows unchanged below. v0.2.0 adds 7 unittest cases (25 expected total, not an executed count), plus runtime knowledge CLI smoke coverage in the existing four OS/Python CI jobs. Check actual logs for the exact v0.2.0 commit. At authoring, tests and CI results are NOT_RUN; no external SDK, target project, field execution or independent review is claimed. New rule metadata checks do not establish target-system correctness. Official URLs were checked 2026-12-10; online docs may change.

---

# Code Clinic v0.1.0 — 实际验证

- 环境：Python 3.13.5，SQLite 3.46.1，Linux 隔离容器。
- 输入知识包 SHA-256：`d0f20b01cdd1a75e6a62ed29760ffdfab37563f5870c871094f4ac0d48d521cf`。原始10文件逐字节比对一致，64张卡的 ID、来源引用及 candidate 状态检查通过。
- 自带测试：18/18 PASS，0 skipped；五个 CLI 均实际进行了冒烟测试。
- 测试包括 import SCC、语法错误、动态导入提示、扫描上限、长链 SCC、SQLite 只读及原哈希不变、缺失文件及 WAL sidecar 拒绝、模型安全反例、无法完成的路径、循环提示、候选卡来源和报告证据结构。
- 未执行：外部 ARCADE、Trellis 插件、deslop-please、Import Linter、TLA+/TLC、P、Hypothesis、mutmut、MCP Inspector、Windows Sysinternals、实际目标仓库诊疗及真实独立复审。未安装任何外部工具。
- 原教材 PDF 不在输入 ZIP 中；本轮未复核原书页，也未将知识卡晋级。原包的历史测试与此次测试分开。
- 此验证仅覆盖本技能的工具及包装，不证明任何目标系统完成生产整改。

## unittest 输出

```text
test_all_knowledge_cards_candidate_and_source_resolved (test_clinic.ClinicTests.test_all_knowledge_cards_candidate_and_source_resolved) ... ok
test_db_absent_not_created (test_clinic.ClinicTests.test_db_absent_not_created) ... ok
test_db_sidecar_rejected (test_clinic.ClinicTests.test_db_sidecar_rejected) ... ok
test_dynamic_hint_and_syntax_error (test_clinic.ClinicTests.test_dynamic_hint_and_syntax_error) ... ok
test_exact_knowledge_card_keeps_status (test_clinic.ClinicTests.test_exact_knowledge_card_keeps_status) ... ok
test_field_pass_requires_field_evidence (test_clinic.ClinicTests.test_field_pass_requires_field_evidence) ... ok
test_import_cycle_and_duplicate_names (test_clinic.ClinicTests.test_import_cycle_and_duplicate_names) ... ok
test_model_invalid_endpoint (test_clinic.ClinicTests.test_model_invalid_endpoint) ... ok
test_model_missing_recovery (test_clinic.ClinicTests.test_model_missing_recovery) ... ok
test_model_progress_possible_but_cycle_reported (test_clinic.ClinicTests.test_model_progress_possible_but_cycle_reported) ... ok
test_model_safety_counterexample (test_clinic.ClinicTests.test_model_safety_counterexample) ... ok
test_report_example_valid (test_clinic.ClinicTests.test_report_example_valid) ... ok
test_report_missing_check (test_clinic.ClinicTests.test_report_missing_check) ... ok
test_report_unknown_reference_rejected (test_clinic.ClinicTests.test_report_unknown_reference_rejected) ... ok
test_scan_limit (test_clinic.ClinicTests.test_scan_limit) ... ok
test_scc_iterative_long_chain (test_clinic.ClinicTests.test_scc_iterative_long_chain) ... ok
test_sqlite_metadata_does_not_modify_or_expose_rows (test_clinic.ClinicTests.test_sqlite_metadata_does_not_modify_or_expose_rows) ... ok
test_src_layout_alias (test_clinic.ClinicTests.test_src_layout_alias) ... ok

----------------------------------------------------------------------
Ran 18 tests in 0.112s

OK
```
