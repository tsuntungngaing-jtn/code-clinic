# 教材知识路由及来源纪律

原知识包保留在 `textbook-knowledge-pack/`。以下映射是 Code Clinic 的工程索引，不增加新教材知识卡或晋级候选状态。

| 主题 | 原书 source_id | 推荐卡片 |
|---|---|---|
| Agent 指令、协议、检索、上下文 | pe | pe-concept-01/03/04/05/06, pe-rule-01/02/03/04 |
| 算法、图、索引、复杂度 | al | al-concept-01–06, al-rule-01–03, al-formula-01/02 |
| 数据模型、查询、存储、演进 | dd | dd-concept-01–06, dd-concept-12 |
| 并发、部分故障、幂等、事务 | dd | dd-concept-07/08/09, dd-rule-01/02/03 |
| 批处理与流处理 | dd | dd-concept-10/11/12 |
| 权限及防护范围 | sr | sr-concept-01–05, sr-rule-01 |
| 架构易理解、变更、恢复 | sr | sr-concept-06–09, sr-concept-16/18, sr-rule-02/03 |
| 分层测试、部署、日志 | sr | sr-concept-12–15 |
| 责任、事故与复盘 | sr | sr-concept-17/19/20/21 |

查卡示例：`python scripts/clinic_knowledge.py dd-rule-02 sr-rule-02`。输入精确 ID 可返回 locator、support、status 及原 content。关键词仅做文本匹配，不是语义检索或独立验证。

引用格式示例：`[dd-rule-02, dd, PDF 299–303, support=inference, status=candidate]`（实际 support 以原卡片为准）。引用前通过脚本查实际字段；未复核原 PDF 的情况下，只说“知识包记录/候选规则”，不要说“教材已证明”。64条均为 candidate；原包49个主章为点读，非全章覆盖。原知识包的 22/23 测试是过去转换仓库的记录，不是此次技能包测试。原 PDF 只在原转换环境记录，未附带。

本技能的八项方法、状态机/事务示例和脚本均为原创工程适配。使用实际外部工具时记录版本、来源和命令；不要把工具名、教材卡或知识图边视为已执行验证。

## 官方工程参考路由（v0.2.0）

Agent/授权/恢复/入口/独立审核问题使用 `agent-runtime-knowledge-pack/README.md` 与 `playbook.md`。运行 `python scripts/clinic_knowledge.py --runtime ARE01 ARE06`，或关键词查询。ARE 规则与教材 candidate 分库，来源引用仅为 REFERENCE_ONLY；不改变教材知识包。

## Agent 智能工程路由（v0.3.0）

提示/上下文、科学审核、Agent Harness、动态编排、持久化与评估使用 `agent-engineering-knowledge-pack/playbook.md`；`--agent` 优先查已导入原包，否则查询内置18条候选适配卡。与 ARE 和原教材分库；避免重复 ID（如 dd-rule-02）跨库混用。

## PSI 生产系统集成路由（v0.4.8）

使用 `production-integration-knowledge-pack/playbook.md`。--psi 查询 PSI01–06、RI/PSNA/RD 原卡索引、OPS-R01–08 与 MS/PY/NI 来源 ID。精简教材卡保留 PDF 文件页及原状态，完整卡以原包导入为准。来源证据与工程适配分离，全部 REFERENCE_ONLY。D04/D06 结合 RI/PSNA 生命周期、D07 结合 RD 和现有 DDIA、D05/D08 结合实际 Windows 文档及控制评估候选。不得以知识包替代真实 API/权限/业务状态证据。
