---
name: code-clinic
description: Diagnose, repair, simplify and verify software systems, algorithms, data structures, databases, state machines and agent workflows. Use for recurring bugs, green CI with broken real execution, architecture drift, deadlocks, inconsistent state, deployment and recovery failures, code review, or full-stack health checks. Integrates Trellis, SRE, EDR, ARCADE-style dependency analysis, deslop-please-style simplification, Statecharts, Simple Database principles and TLA+ with source-indexed textbook, agent engineering and model-based acceptance testing and bootstrap/lifecycle engineering and source-indexed system implementation guidance.
metadata:
  version: "0.4.8"
  language: "zh-CN, en"
  knowledge-status: "candidate"
  runtime-knowledge-status: "engineering_adaptation / REFERENCE_ONLY"
---

# Code Clinic | 代码与数据系统诊疗

## 目标

恢复用户真正需要的行为，而不是让报表、预检或测试数字变绿。先区分需求、设计假设、实际外部约束、代码缺陷与证据缺口；再定位第一个因果断点，选择最小可逆整改，验证安全性与执行活性。适用于一般软件，不绑定 Paper2Simu、COMSOL、操作系统或特定语言。

## 入口与边界

- `TRIAGE`：单个可定位缺陷；走最小必要的 AUD 阶段，说明未执行项。
- `FULL_AUDIT`：反复失败、CI 通过但现场失败、升级回归、跨层状态不一致、用户要求全面体检；逐项走 AUD01–08。
- `DATA_CLINIC`：算法、数据结构、数据库、并发与一致性；优先 L04、L06、L07、L08。
- `DESIGN_REVIEW`：尚无运行系统；核对需求与模型，明确没有现场证据。
- `REPAIR`：用户授权代码修改时，实际建立回归、修复、执行测试并提交证据；没有写权限则只给可用补丁/方案，不能声称已提交。

冻结目标、基线版本、实际部署身份、最后已知成功、可变/不可变约束、授权范围与外部依赖。若用户只要求诊断，不擅自改代码。代码写权限不代表生产执行、许可证、账户、权限、部署或远程节点操作授权。优先使用隔离副本；不执行不可信仓库内容、不披露秘密、不自动安装第三方工具。除非用户明确要求且具备真实授权，不改变生产状态。不能模拟管理员授权、独立审查、真实原生执行或 CI。

## 八项诊疗视角（L01–L08）

| ID | 方法 | 核心问题 |
|---|---|---|
| L01 | Trellis / 需求追踪 | 这项机制究竟满足谁的什么需求？ |
| L02 | SRE / 可靠性 | 第一个因果故障在哪？恢复是否真正可达？ |
| L03 | EDR / 工程设计决策审查 | 哪些旧假设应保留、替换或废止？ |
| L04 | ARCADE-style / 架构依赖 | 生产者、消费者、数据所有者、依赖及执行入口是否完整？ |
| L05 | deslop-please-style / 减法重构 | 是否有重复、无消费者、无价值的门禁或抽象？ |
| L06 | Statechart / 状态机 | 状态、事件、守卫、恢复、超时是否合理？ |
| L07 | Simple Database / 数据系统 | 是否只有可信状态所有者？事务、幂等、索引、迁移是否正确？ |
| L08 | TLA+ / 形式化与性质验证 | 安全不变量及合法任务的活性是否成立？ |

八项视角是本 Skill 的工程组合，不等同于已安装八个第三方工具。具体方法见 `references/clinic-lenses.md`；实际工具可用性按 `references/tool-matrix.md` 核验。EDR 指本 Skill 的工程设计/决策复审约定；Simple Database 指优先采用简单可靠的数据存储原则，不假定某个同名软件包。

## 执行顺序：AUD01–AUD08

1. **AUD01 历史定位**：核对真实版本、last-known-good、故障 oracle；仅对可比版本用 git bisect，不可测版本记 UNTESTABLE。
2. **AUD02 差异审查**：源码、调用者/被调用者、数据契约、异常、部署及测试；建立需求—实现—证据追踪表。
3. **AUD03 架构与数据体检**：调用图、依赖图、DSM、SCC、生产者/消费者、状态所有权、事务边界、数据结构和复杂度。
4. **AUD04 正常/失败对照**：从真实用户入口逐站对照身份、输入、权限、资源、执行、持久化、结果；不以局部 PASS 替代端到端证据。
5. **AUD05 最小复现**：构造正例、失败例、非法负例；单变量故障注入；识别首个因果断点和反事实。
6. **AUD06 状态与性质**：设计状态图、并发历史、属性测试及有界模型；安全和活性分开报告，记录公平性、外部依赖与模型边界。
7. **AUD07 测试有效性**：验证副作用及实际行为；故意恢复错误（隔离副本）检查定向变异；报告 killed/survived/error/not-run。
8. **AUD08 整改与复审**：先证明失败，再最小修复，执行影响范围回归及真实入口集成，复查精确 HEAD/CI；报告未通过项与下一步。

详细输入、输出、停止规则见 `references/audit-playbook.md`。同一故障三次无效因果修复后，必须重新评估架构及测试 oracle，不继续堆补丁；不能放宽真实安全约束。

## 读教材知识包（按需）

原始知识包完整保存在 `references/textbook-knowledge-pack/`。先读 `references/knowledge-routing.md`，按问题选择卡片，而不是全部载入。

- 4 本书，49 概念、13 规则、2 公式，共 64 张候选卡。
- `source-index.json`、`coverage.json`、`knowledge-graph.json` 保留原始来源、覆盖及候选状态。
- 教材主张引用卡片 ID、source_id、物理 PDF 页码。区分 source/derived/inference，不能把候选推断当作原文或生产规则。
- 原 PDF 未随包交付；需要原文复核时，要求取得对应版本/哈希的合法来源。原包验证报告并非本 Skill 的验证结果。
- 工程方法、示例、脚本是 Code Clinic 的原创工程适配，不宣称由教材直接推出。

## 官方 Agent Runtime Engineering 知识包（v0.2.0）

遇到 Agent、无人值守、授权、入口、重启、跨版本、长任务或独立审核问题，必须先读 `references/agent-runtime-knowledge-pack/README.md` 与 `playbook.md`，按适用 ARE01–08 检索规则及来源，纳入现有 AUD/L 诊疗，不另建门禁。官方来源包括 Google IAM/ADK/AIP/SRE、OpenAI Agents SDK/Codex、Anthropic Claude Code、Microsoft 服务生命周期。规则为原创工程适配，非目标系统验证；具体 API 需复核实际版本。普通非 Agent 问题按需使用。

审查须明确合法长期委托的真实生产者及消费者；缺少入口不等于 FIRST；稳定授权身份与短期运行实例分开核验；独立领域判断、资源授权、确定性事实分离；保留原操作 ID、状态和预算。采用 AR01–AR12 适用验收、真实入口正负对照及定向变异。只借鉴机制，不默认引入第三方 SDK 或平行状态机。

## Agent 工程与提示/上下文知识（v0.3.0）

涉及 Agent 规划、独立科学判断、工具调用、任务派生、持久化或 Agent 评估，除 ARE 规程外，读 `references/agent-engineering-knowledge-pack/README.md`、`playbook.md`，按问题查 `--agent`。来自用户上传的81张候选卡；Git 内提供18条精简路由规则，完整原包通过指定 ZIP 校验导入，不把引用卡当作已独立验证。优先明确任务目标/输出、上下文选择、确定性编排/动态判断边界、独立角色、阶段产物、实际工具调用和完成条件。会话、业务状态和外部操作账本分别恢复。先机械评估、再领域评估，保留失败切片；不以提示或模型评分替代实际副作用、授权或现场证据。Windows 生命周期仍按 ARE07 和实际平台核对。只扩展现有诊疗流程，不创建新开发编号或运行门禁。

## 系统级模型验收驱动（MBT，v0.4.5）

对多组件整合、无人值守、历史恢复、连续失败或首次上机/交付前最终开发，FULL_AUDIT + REPAIR **必须**先读 `references/model-based-testing/README.md`、`playbook.md`，将 MB01–MB08 映射至原 AUD01–08。先冻结有限交付范围和必要场景，再一次性审查所有生产者→消费者→实际副作用缺口，集中整改，最后从真实入口执行完整联合正负例。不得将局部补丁、模型通过或 CI 绿当作整系统交付。

沿用现有需求编号、状态所有者及 ARE/AR；独立参考模型与实现分离。生成状态/转换/相邻转换对及命名端到端测试候选，使用实际入口适配器与可观察 oracle 验证；Python 优先复用 pytest/unittest、可用时 Hypothesis stateful；TLA+ 检查模型性质，变异检查测试灵敏度。记录 planned vs observed vs assertion-passed coverage、未连接边、真实环境边界和精确 HEAD。仅当冻结的必需软件场景全部通过才能建议候选冻结。不要把软件缺口改称现场依赖，不因新发现的非必要扩展无限延长开发。仅局部 TRIAGE 时按需选用，不新增运行时门禁。

## 自举与生命周期工程（BLE，v0.4.6）

遇到安装后无法执行、入口缺失、首次登记、持续 HOLD、重启或跨版本失败，必须读取 `references/bootstrap-lifecycle/playbook.md`，结合 ARE/AR 与 MBT 执行 BLE01–08。冻结最小合法初始环境和下一可观测业务目标；追踪每个必需生产者、消费者及真实副作用。区分一次性基础节点授权和日常任务自动执行。缺少默认路径不是 FIRST；在实际授权内实现登记、启动、发现、重绑、恢复和幂等协调，而不只是准确拒绝。不能用真实缺失的权限或独立判断冒充已满足条件。

固定适用 B01–B08 联合验收，尤其要求从空项目登记与合法节点委托出发，经实际生产者到真实消费者，并越过已复现的原始阻断；必要 OS/AI/vendor 边界可受控，但不能预制被测登记、回执或模拟被测协调器。失败返回具体文件、函数、行号、异常/守卫、原始 OS 错误及缺失生产者。保留原始身份、历史和预算。通过下一站点的有限验收不等于全系统或现场完成；不因后续非必要范围阻止该站结案。BLE 是内部工程组合，不新增运行门禁，不默认引入第三方平台。


## 系统级实施工程（SIE，v0.4.7）

遇到实际生产者缺失、Windows 动态服务、独立隔离观察、可信实例重绑、持久化恢复或端到端集成失败时，必须读取 `references/system-implementation-knowledge-pack/playbook.md`，沿用 AUD/ARE/BLE/MBT，按 SIE01–05 实施，而非增加审计门禁。

- 新教材包：DDIA 2017 年版、Windows Internals 第七版两卷；23 概念、8 候选规则。原 PDF 未附，23 章部分覆盖，DDIA 第12章缺失，所有工程使用仍为 REFERENCE_ONLY。
- 使用 `python scripts/clinic_knowledge.py --system WI1-C07 DDIA-C08 R04` 查询内置31条精简路由卡；使用 `python scripts/import_system_pack.py "/path/to/textbook-knowledge-pack(1).zip"` 校验并导入完整原始知识包，再用同一入口检索。保留原状态、来源及页码；不得把原包 verified 当独立复核。
- 优先核验实际 checkout、运行工具和权限。能写 GitHub 不等于能执行完整测试。无法本地验证时采用已授权隔离 CI 或明确未执行；不声称后续自动完成。
- `python examples/system_reference.py -v` 提供便携子进程配置握手、SQLite 丢失响应恢复两个小实验。不是 Windows 安全边界、真实独立证明、Provider 恢复或目标系统验收。其余参考实现按 playbook 明确 NOT_RUN。
- 复用原始授权及账本；只在必要测试边界使用受控外部依赖，实际执行生产入口，记录副作用、原始操作身份、预算、错误及精确 HEAD。严格服从用户冻结的有限交付范围，不扩展到后续功能。

## 生产系统集成工程（PSI，v0.4.8）

遇到服务角色切换、隔离控制评估、动态启动绑定、历史/数据库迁移、产物权限合同及部署到实际执行的整合问题，读取 `references/production-integration-knowledge-pack/playbook.md` 与 `acceptance-matrix.md`；按 PSI01–06 路由，沿用 SIE/BLE/MBT/AUD，不新增运行门禁。

- 合并用户生产运维包（3本书、32概念、8派生候选规则）及先前17项 Microsoft/PyWin32/NIST 官方索引。保留40条精简教材路由和6项原创模块，原包通过 SHA-256 精确导入。84章仅27章选段复核，57章只索引；原 PDF 未附；upstream verified 不等于独立复核。全部工程应用 REFERENCE_ONLY。
- `python scripts/clinic_knowledge.py --psi PSI04 OPS-R06 RD-C03-02` 查询；`python scripts/import_production_pack.py /path/to/production-operations-knowledge-pack.zip` 保留完整原卡。未导入时只能使用精简索引。原有 DDIA、Windows Internals 继续通过 --system 使用。
- 明确真实生产者/消费者、服务应用就绪、旧状态兼容及真实控制观察；只在合法授权及受控测试资源范围内工作，禁止放宽原信任或以合成观察替代实际事实。NIST 控制项为选读参考，不声明合规；PyWin32 示例与实际安装版本核对，不照搬宽权限演示。
- 迁移按先兼容、再迁移和完整性核验、后清理的次序；保持原任务、原历史、原预算。端到端联合测试从真实最小合法输入开始，故障前后验证可观察副作用。记录所有尚未闭合软件路径及现场限制。

## 核心诊疗原则

1. 每个门禁/字段/状态明确目的、输入、输出、状态所有者、真正约束和后果。无消费者或无用户需求的机制是审查候选，不可仅凭静态结果删除。
2. 区分确定性事实验证、资源授权和专业判断。真实授权可复用；不能将缺失证据变为默认允许。合法权限有效时避免重复审批；未知状态只阻断相关风险范围。
3. 同一操作超时不表示失败、未启动或可重试。查原操作与实际副作用；在幂等性和原身份已证明时才重试。不要重置原预算或凭缺文件推断首次。
4. 分离 FIRST、REGISTERED_NOT_STARTED、RESTORE、UNKNOWN。FIRST 必须有真实来源；初始化事务原子发布、不覆盖、可恢复；技术版本身份不同于授权。
5. 使用简单数据模型和单一可信所有者；派生视图可重建。检查重复 ID、孤儿引用、事务交错、丢失确认、时钟、迁移兼容与查询成本。
6. 安全性不能靠拒绝所有工作证明；活性不能靠放行未知权限证明。要同时验证合法任务能完成、非法任务不会执行。
7. 从实际入口走到目标副作用。隔离环境只替换必要的外部边界；记录 mock、skip 和 field-not-run；局部测试绿不能证明生产闭环。

## 自带轻量工具（Python 3.10+，标准库）

在 skill 根目录运行，所有工具默认只读目标，JSON 输出写 stdout。重定向由调用者决定；不得把生成报告写进生产数据库。

```sh
python scripts/clinic_scan.py /path/to/repo
python scripts/clinic_db.py /path/to/copied.sqlite
python scripts/clinic_model.py examples/entry-model.json
python scripts/clinic_mbt.py examples/mbt-model.json
python scripts/clinic_knowledge.py dd-rule-02 sr-rule-02
python scripts/clinic_knowledge.py --runtime ARE01 ARE06
python scripts/clinic_knowledge.py --agent r-route book-prompt-rule-02
python scripts/clinic_knowledge.py --system WI1-C07 DDIA-C08 R04
python examples/system_reference.py -v
python scripts/clinic_validate.py examples/clinic-report.json
python -m unittest discover -s tests -v
```

- `clinic_scan`：Python AST 模块/内部导入、SCC、重复函数名与动态导入提示；不是全语言 ARCADE，也不是调用可达性证明。
- `clinic_db`：只读 SQLite 元数据和完整性检查；不读取业务行，不创建/修改账本。优先使用可信离线副本；活动数据库须使用一致快照，不擅自复制 WAL 数据库。
- `clinic_model`：有限显式图的可达性、安全反例、无法到达目标的状态和非目标循环提示；不是 TLA+ 公平活性证明。
- `clinic_mbt`：有限显式图路径候选、必需旅程及映射缺口；不会执行目标或证明实现覆盖。
- `clinic_knowledge`：默认检索原教材包，不提升 candidate；`--runtime` 检索 ARE 工程适配规则，附来源索引，不将 REFERENCE_ONLY 提升为目标证据。
- `clinic_validate`：检查报告结构、状态和证据引用；结构通过不证明结论真实。

## 交付和证据等级

使用 `assets/report-template.md` 与 `assets/report.schema.json`；必要时写 `clinic-report.json`，同时输出人类可读报告。每项 AUD 与八个视角都注明实际执行/未执行与理由。

状态：`NOT_RUN`, `UNTESTABLE`, `BLOCKED`, `FAIL`, `STATIC_FINDING`, `IMPLEMENTED`, `CONTROLLED_PASS`, `FIELD_PASS`。报告级别与单项检查分开。已修复项注明新旧版本、回归命令、退出码、真实输出/日志、mock 边界。FIELD_PASS 只可由真实现场证据支持。未经复核的旧记忆、用户报告和第三方材料注明来源和不确定性。

最终必须回答：实际恢复了什么？还卡在哪里？为何不是重复审批或新门禁？有哪些尚未测试的条件？有没有增加复杂度？下一步最小可执行任务是什么？若不能进行修改或测试，直接说明，不伪造提交或背景运行。
