# Code Clinic v0.4.8

通用代码诊疗、数据系统体检、架构减法重构及验证 Skill。核心是「八项诊疗视角 × AUD01–AUD08」，不是八道门禁。适合 Agent 工具、仿真编排、数据库、业务软件和普通程序。

## 使用方式

1. 解压，保留 `code-clinic/` 完整目录；在支持 Agent Skills 的客户端中，按该客户端的 Skill 安装方式导入目录或将目录放入已配置的 Skills 路径。普通聊天也可上传整个 ZIP，并明确要求读取 `SKILL.md` 及需要的 references；是否能直接执行脚本取决于当前客户端的工具权限。
2. 启用后输入：

> 使用 code-clinic，模式 FULL_AUDIT + REPAIR。对目标仓库按八个诊疗视角及 AUD01–AUD08 实际检查、复现、整改与验证。优先恢复目标行为，允许删除冗余代码，保留真实授权及数据约束。报告确切源码、测试、CI 和未运行项。不要擅自部署或操作生产环境。

3. 对单一 BUG 使用 TRIAGE；算法/数据库问题使用 DATA_CLINIC。调用者可明确只读、隔离测试或代码写入范围。

## 目录

- `SKILL.md`：触发、流程、边界与交付规范。
- `references/clinic-lenses.md`：Trellis、SRE、EDR、ARCADE-style、deslop-style、Statechart、Simple Database、TLA+ 八个视角。
- `references/audit-playbook.md`：AUD01–AUD08。
- `references/knowledge-routing.md`：按问题查四本教材知识卡。
- `references/agent-runtime-knowledge-pack/`：15 份官方文档索引、8 张 ARE 工程规则、AR01–12 适用验收与定向变异规程。
- `references/tool-matrix.md`：外部工具与实际验证边界。
- `references/textbook-knowledge-pack/`：原始10文件原样保留。
- `scripts/`：Python 3.10+ 标准库 CLI。
- `assets/`：报告 Markdown 模板及 JSON Schema。
- `examples/`：有限状态图和报告示例，不是实际项目证据。
- `tests/`：原有18项及新增 ARE 知识包回归测试。
- `VALIDATION.md`：本次打包真实验证记录。

## 本地自检

```sh
python -m unittest discover -s tests -v
python scripts/clinic_scan.py /path/to/repo
python scripts/clinic_db.py /path/to/consistent-offline.sqlite --quick-check
python scripts/clinic_model.py examples/entry-model.json
python scripts/clinic_mbt.py examples/mbt-model.json
python scripts/clinic_knowledge.py dd-rule-02 sr-rule-02
python scripts/clinic_knowledge.py --runtime ARE01 ARE06
python scripts/clinic_validate.py examples/clinic-report.json
```

工具不自动安装第三方库或写入目标，不应对活动生产数据库使用 immutable 模式。只在具备合法访问权限的仓库、离线副本及隔离环境中执行。需真实部署、CI、外部模型检查或独立复审时，由使用 Agent 在其实际环境执行，并记录限制。

## v0.2.0 的工程诊疗扩展

针对 Agent 执行活性，先检查真实生产者、既有授权、原生副作用与持久化，再决定是否修复。官方参考不是生产安全证明，使用者仍须按目标合同及实际环境验证。保留八项方法和所有教材卡，不默认安装 SDK。

## v0.3.0 Agent 工程知识接入

使用 `references/agent-engineering-knowledge-pack/playbook.md`，按需运行 `python scripts/clinic_knowledge.py --agent r-route book-prompt-rule-02`。Git 内含18条路由卡及原始 ZIP 的 SHA-256 清单；完整81张源卡通过 `python scripts/clinic_import_agent.py /path/to/agent-engineering-knowledge-pack.zip` 原样导入。未导入时不得声称完整原包已部署。现有教材及 ARE 不变；候选知识不升级为生产证据。

## v0.4.5 模型验收驱动开发

新增 [MBT 知识包与规程](references/model-based-testing/README.md)，用于首次交付和复杂系统整合。以有限必需场景、真实入口的模型一致性测试和实际副作用作为验收，不再用零散补丁代表最终交付。内置 clinic_mbt.py 仅生成有限图候选；目标执行适配器由项目实际测试实现。外部 Skill/框架不随包安装。保留 v0.3.0 的所有知识和工具。

## v0.4.6 自举与生命周期工程（BLE）

新增 [BLE01–08 规程与 B01–08 联合验收](references/bootstrap-lifecycle/playbook.md)。针对入口缺失、首次登记、服务重启和持续 HOLD：要求真实生产者、合法自举、幂等协调和实际消费者调用；从空项目登记验证越过原阻断，记录源码级失败证据。参考 Kubernetes、Windows SCM、Temporal、Slurm 的官方设计，不新增生产门禁或第三方依赖。保留 MBT、ARE/AR 和原八项视角。此版本为文档规程升级，未宣称目标项目或本次完整测试套件通过。

## v0.4.7 系统级实施工程

新增 [SIE 实施规程](references/system-implementation-knowledge-pack/playbook.md)，3 本教材的31条精简索引及官方 API 参考，保留原 AUD、BLE、MBT 和 ARE。完整原始教材包通过精确 SHA-256 导入；未导入时内置的是精简卡而非完整附件。

```sh
python scripts/clinic_knowledge.py --system WI1-C07 DDIA-C08 R04
python scripts/import_system_pack.py "/path/to/textbook-knowledge-pack(1).zip"
python examples/system_reference.py -v
```

便携参考实验的两个测试在隔离 Linux 环境运行通过，提交的示例文件 Git blob 与测试文件一致。真实 Windows 服务、独立隔离签署、Provider 和目标联合验收尚未验证；全仓回归未执行。不得将实验结果当作 Paper2Simu 的 ST-003 通过证据。

## v0.4.8 生产系统集成（PSI）

[PSI 知识包](references/production-integration-knowledge-pack/README.md) 合并生产运维教材32概念、8规则及17官方来源索引；6个工程模块覆盖服务生命周期、独立观察、动态绑定、历史迁移、产物所有权及连续验收。复用 SIE/BLE/MBT；不新增审批。完整原教材归档使用 SHA-256 导入，内置40条精简路由。所有工程使用 REFERENCE_ONLY，未宣称完整官方文档或原 PDF 已复核。

```sh
python scripts/clinic_knowledge.py --psi PSI01 PSI04 OPS-R06 RD-C03-02
python scripts/import_production_pack.py /path/to/production-operations-knowledge-pack.zip
```
