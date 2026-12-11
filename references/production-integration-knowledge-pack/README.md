# 生产系统集成与运维知识（PSI）

合并两个来源：用户上传的 production-operations-knowledge-pack.zip（Release It! 第二版、The Practice of System and Network Administration 第三版第1卷、Refactoring Databases 2006）与上一轮 PSI 官方参考索引（Microsoft 10、PyWin32 4、NIST 3）。

内置 40 条精简教材路由、17 项官方来源、6 项原创 PSI 工程适配；完整教材卡和原始元数据由精确归档导入，不要求重复上传已有附件。原包 2,275 PDF 文件页、84 章索引、27 章选段、32 概念、8 派生候选规则、0 公式；这是上游覆盖声明，不是本次全书审核。两份 ZIP 的摘要记录在索引和清单中。所有工程使用 REFERENCE_ONLY。既有 Windows Internals/DDIA 仍通过 --system 查询。

- [实施规程](playbook.md)
- [验收矩阵](acceptance-matrix.md)
- [精简索引及来源](routing-cards.json)
- [原教材包完整性清单](archive-manifest.json)

```sh
python scripts/clinic_knowledge.py --psi PSI04 OPS-R06 RD-C03-02
python scripts/import_production_pack.py /path/to/production-operations-knowledge-pack.zip
```

不随本模块安装 Windows 服务、第三方工具或改变 Paper2Simu。官方资料全文及固定 PyWin32 版本尚未归档；先核对真实版本。完整教材包原样导入后才可查询全部原始字段。
