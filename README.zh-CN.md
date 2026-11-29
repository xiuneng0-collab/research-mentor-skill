# 科研导师 Research Mentor

面向研究设计、证据审查、论文修改和可复现科研图表的 agent skill。

## 直观看效果

科研导师支持从 **科研问题与证据审查 → 研究设计 → 建模与计算 → 验证 → 图表与论文修改** 的 AI 辅助工作流。高级仿真依赖外部求解器和可视化软件，skill 本身不是求解器；结果仍需研究者核查。

### 三维压缩流仿真演示

以下动图由项目提供的 AeroShock 原始视频转换，展示同一类仿真的不同视角，并非对 skill 的独立性能评测。

| Mach 5.93：压力、密度与温度场 | 尾流：压力、温度与速度 |
| --- | --- |
| ![压力、密度和温度场随时间变化](showcase/media/aeroshock-fields.gif) | ![尾流压力和速度可视化](showcase/media/aeroshock-wake.gif) |
| [观看原始视频](showcase/media/aeroshock-fields.mp4) | [观看原始视频](showcase/media/aeroshock-wake.mp4) |

原视频标注使用 OpenFOAM 和 ParaView。这里展示的是数值可视化；成功运行或视觉相似不等于完成实验验证或网格收敛验证。项目报告说明部分收敛及独立验证仍待补充，NASA 定量对照需复核。详见[航空航天报告](showcase/aerospace/report.pdf)。

### 更多展示

| 多物理场建模 | 城市绿地降温研究 |
| --- | --- |
| [![多物理场项目展示海报](showcase/media/multiphysics-poster.png)](showcase/media/multiphysics-poster.png) | [![城市绿地降温研究展示海报](showcase/media/urban-cooling-poster.png)](showcase/media/urban-cooling-poster.png) |
| 项目提供的流体、传热、结构应力与燃烧工作流概览。 | 基于论文预处理数据的项目展示，详见[遥感环境报告](showcase/remote-sensing/report.pdf)。 |

海报包含示意图和项目报告的结果，属于展示素材，不能替代独立验证。更多学科、报告及许可说明见[完整跨学科案例](showcase/)。

这是公开发布前草稿。将完整的 [`research-mentor`](research-mentor/) 文件夹（或从 [预发布 ZIP](research-mentor-skill-preview.zip) 解压）复制到客户端配置的 skills 目录，并按客户端说明刷新；保留参考资料和脚本。核心内容主要为中文，跨客户端兼容性尚未系统测试。

项目级安装位置可参考：Codex 的 `.agents/skills/`，以及 Claude Code 的 `.claude/skills/`。安装后开启新会话，并参考 [Codex 安装说明](https://developers.openai.com/api/reference/cli)和 [Claude Code 文档](https://code.claude.com/docs/en/skills)。安装前请阅读 skill 指令和需要运行的脚本。

试用示例：

- 研究设计：“审查以下研究方案，列出假设、证据缺口和下一步验证计划。”
- 审稿回复：“基于审稿意见和稿件片段，逐条整理回复、修改位置及仍需补充的证据；不要编造分析或引用。”
- 科研图表：“依据我提供的数据规划可复现图件包，列出脚本、数据字典、假设和检查项；示例数据明确标注为合成数据。”

这些提示只是使用示例，不是性能评测结果；实际输出取决于模型、输入资料和可用工具。

浏览[跨学科演示材料](showcase/)：涵盖研究、仿真与可编辑图件。报告由项目提供，需结合各自的复现范围和限制阅读，不能视为独立性能评测。

研究者需独立核查引用、计算和结论；合成数据必须明确标注。项目 skill 和原创文档采用 [MIT 许可证](LICENSE)；演示材料中的第三方图件、数据和软件适用各自条款，详见[素材说明](showcase/)。[English](README.md)
