# Agent Runtime Engineering (ARE) knowledge pack v0.2.0

适用于 Agent 宿主、长时任务、无人值守、授权、持久化及真实执行失败；不绑定任何供应商、仿真软件或操作系统。不是九至十六道新门禁。适用时在既有 AUD01–08 / L01–08 中执行。

15 份官方文档链接，8 张原创工程适配规则。source_summary 是简要转述，rule/tests/limits 是 Code Clinic 自己的适配；REFERENCE_ONLY 不能提升为目标系统证据。链接核验日期 2026-12-10；线上文档会变化，采用具体 API 前核对实际版本、平台、权限和接口。无原文全文复制，无供应商 SDK 安装。

| ID | 主题 | 主要来源 |
|---|---|---|
| ARE01 | Delegated authorization / 长期委托 | G-IAM, G-WIF, A-PERM |
| ARE02 | Deterministic orchestration / FIRST 与状态 | G-ADK-C, G-ADK-S, G-AIP155 |
| ARE03 | Guardrails / 确定性核验 | O-GUARD, G-ADK-C, A-HOOK, A-PERM |
| ARE04 | Agent harness / Agent 宿主 | O-CODEX, O-TRACE, A-HOOK |
| ARE05 | Independent domain review / 独立审核 | A-SUB, O-GUARD, O-TRACE |
| ARE06 | Durable operation identity / 幂等恢复 | G-AIP155, G-AIP151, G-ADK-S |
| ARE07 | Service lifecycle / 宿主重启 | M-SID, M-REC, G-WIF |
| ARE08 | Failure isolation / 故障隔离 | G-SRE, G-AIP151 |

查询：`python scripts/clinic_knowledge.py --runtime ARE01 ARE06`；默认教材检索不变。来源：source-index.json。规则：rules.jsonl。执行：playbook.md。引用格式 [ARE01, G-IAM, checked 2026-12-10, engineering_adaptation, REFERENCE_ONLY]；目标证据另列真实路径、提交、命令、日志及证据等级。
