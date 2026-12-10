# Agent 工程知识接入（Code Clinic v0.3.0）

用户上传包（2026-12-10）已检查；源包含 62 概念、18 规则、1 公式、22 来源及 14 候选关系。两本新增书的21章为选读覆盖，非全文语义评审。原书和网页快照未随上传 ZIP 附带。源包报告结构 PASS，不是现场验证。

本目录是可直接随 Git 部署的工程路由与原创规程：routing-cards.jsonl 为18条源规则的精简工程适配，保留候选地位、原ID及来源定位，playbook.md 是接入既有 AUD/L/ARE 的方法，不新增运行门禁。完整81张源卡不声称已在 Git 内；通过 `python scripts/clinic_import_agent.py /path/to/agent-engineering-knowledge-pack.zip` 在本 Skill 的 original/ 子目录原样导入经 SHA-256 核对的11文件。已存在不同内容拒绝覆盖。没有 ZIP 时仍可使用内置路由卡。导入后 `python scripts/clinic_knowledge.py --agent book-prompt-rule-02 c-20 r-replay` 读取原候选卡及来源；默认教材、--runtime 分库不变。source-index 与物理页只在原包内完整保留，精简卡不能冒充教材引文。

资料引用保留源卡ID及来源定位，区分源包、工程适配、项目实际结果。勿将知识包当作运行权限，勿因使用 SDK 名称宣称现场 PASS。Windows 服务生命周期仍沿用 ARE07 的 Microsoft 参考；具体 OS/Codex API 按实际版本核验。
