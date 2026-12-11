# Model-Based Testing (MBT) — Code Clinic v0.4.5

原创工程适配；外部来源只作 REFERENCE_ONLY，不证明目标系统通过测试。
适用：复杂生命周期、Agent 调度、事务、并发、历史恢复、反复 CI 绿但系统不运行、首次现场交付。
不新增生产门禁、不默认安装外部框架、不替换现有 Trellis/ARE 或 TLA+。

- playbook.md：模型验收驱动开发及有限结案规则。
- source-index.json：官方指南和第三方参考入口、适用限制。
- ../../scripts/clinic_mbt.py：标准库有限图候选路径及实现映射缺口报告。
- ../../examples/mbt-model.json：通用异步任务样例；不是目标项目证据。
- ../../tests/test_mbt.py：工具自检，不是目标系统验收。

优先用目标项目既有 pytest/unittest 和 Hypothesis RuleBasedStateMachine 实现真实入口适配器。
GraphWalker 用于较复杂的图遍历；Microsoft Accordant 是 .NET 项目可选参考，不是 Python 依赖。
