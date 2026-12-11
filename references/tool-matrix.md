# 工具选择矩阵

本 Skill 不自动下载或安装工具。以下是建议能力，不是本包附带的第三方实现。

| 方法 | 可用时优先工具 | 内置/手动替代 | 证明边界 |
|---|---|---|---|
| 需求追踪 | 项目 Trellis、Spec Kit、RTM | 模板/现有 registry | 不代表需求已被实现 |
| 版本定位 | git log/diff/bisect | 精确 commit 比较 | 不可比环境不做 bisect 结论 |
| 架构 | ARCADE、DSM、Grimp、Import Linter | clinic_scan.py、实际调用轨迹 | AST 静态，动态依赖仍未知 |
| 类型与静态 | Pyright、mypy、语言原生工具 | 查实际定义/调用 | 不证明运行配置正确 |
| 数据 | SQLite 原生工具、目标 DB 的只读诊断 | clinic_db.py | 结构/完整性不证明业务不变量 |
| 形式化 | Statechart 工具、TLA+/TLC、P | clinic_model.py | 有限图不证明一般公平活性 |
| 测试 | pytest、Hypothesis、原生测试框架 | unittest、最小反例 | 受控环境与现场区分 |
| MBT | Hypothesis stateful、GraphWalker；.NET 可参考 Accordant | clinic_mbt.py 候选 + 项目真实入口适配器 | 计划覆盖非实际覆盖；不证明公平活性或现场通过 |
| 变异 | mutmut、隔离源码定向变异 | 手工变异后跑真实测试 | 非完整变异覆盖 |
| 部署与连接 | MCP Inspector、Windows Sysinternals、系统原生诊断 | 已授权只读现场证据 | 不可访问写 NOT_RUN |
| 减法重构 | deslop-please（若实际安装且已读其说明） | L05 机制逐项审查 | 不以代码行数单独衡量复杂度 |

记录格式：`tool/version/command/target_ref/environment/exit_code/output_ref/status/limitations`。若不存在真实命令或结果，不宣称已运行。外部工具版本及安装方式按其当前官方文档核验，不在本包写死版本或安装命令。
