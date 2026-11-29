# 科研导师 Research Mentor

面向研究设计、证据审查、论文修改和可复现科研图表的 agent skill。

这是公开发布前草稿。将完整的 [`research-mentor`](research-mentor/) 文件夹（或从 [预发布 ZIP](research-mentor-skill-preview.zip) 解压）复制到客户端配置的 skills 目录，并按客户端说明刷新；保留参考资料和脚本。核心内容主要为中文，跨客户端兼容性尚未系统测试。

项目级安装位置可参考：Codex 的 `.agents/skills/`，以及 Claude Code 的 `.claude/skills/`。安装后开启新会话，并参考 [Codex 安装说明](https://developers.openai.com/api/reference/cli)和 [Claude Code 文档](https://code.claude.com/docs/en/skills)。安装前请阅读 skill 指令和需要运行的脚本。

试用示例：

- 研究设计：“审查以下研究方案，列出假设、证据缺口和下一步验证计划。”
- 审稿回复：“基于审稿意见和稿件片段，逐条整理回复、修改位置及仍需补充的证据；不要编造分析或引用。”
- 科研图表：“依据我提供的数据规划可复现图件包，列出脚本、数据字典、假设和检查项；示例数据明确标注为合成数据。”

这些提示只是使用示例，不是性能评测结果；实际输出取决于模型、输入资料和可用工具。

浏览[跨学科演示材料](showcase/)：涵盖研究、仿真与可编辑图件。报告由项目提供，需结合各自的复现范围和限制阅读，不能视为独立性能评测。

研究者需独立核查引用、计算和结论；合成数据必须明确标注。项目 skill 和原创文档采用 [MIT 许可证](LICENSE)；演示材料中的第三方图件、数据和软件适用各自条款，详见[素材说明](showcase/)。[English](README.md)
