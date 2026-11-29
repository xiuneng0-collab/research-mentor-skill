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

| 航空航天仿真 | 流体力学：液滴回弹 |
| --- | --- |
| [![航空航天仿真海报](showcase/media/aerospace-poster.png)](showcase/aerospace/report.pdf) | [![液滴回弹案例海报](showcase/media/droplet-poster.png)](showcase/fluid-mechanics/report.pdf) |
| [查看航空航天报告](showcase/aerospace/report.pdf) | [查看流体力学报告](showcase/fluid-mechanics/report.pdf) |

| 金融学：实验资产市场 | 生物医学工程：糖蛋白质组学 |
| --- | --- |
| [![金融论文复现海报](showcase/media/finance-poster.png)](showcase/finance/report.pdf) | [![生物医学工程案例海报](showcase/media/biomedical-poster.png)](showcase/biomedical-engineering/report.pdf) |
| [查看金融学报告](showcase/finance/report.pdf) | [查看生物医学工程报告](showcase/biomedical-engineering/report.pdf) |

### 更多工科与人工智能封面

| 脑启发计算 | 集成电路与 EDA |
| --- | --- |
| [![脑启发计算案例封面](showcase/media/neuromorphic-poster.png)](showcase/electronics/report.pdf) | [![集成电路与 EDA 案例封面](showcase/media/integrated-circuits-poster.png)](showcase/integrated-circuits/report.pdf) |
| 作者数据重绘、电路复跑与条件模型；[查看报告](showcase/electronics/report.pdf)。 | 电路重绘与条件仿真；参数和结果与原文存在差异。[查看报告](showcase/integrated-circuits/report.pdf)。 |

| 计算机：SparseTSF 时间序列预测 | 控制工程：分布式模型预测控制 |
| --- | --- |
| [![SparseTSF 时间序列预测案例封面](showcase/media/sparsetsf-poster.png)](showcase/computer-science/report.pdf) | [![分布式模型预测控制案例封面](showcase/media/control-poster.png)](showcase/control/reference-guided-package.zip) |
| 项目提供的案例概览，具体方法和范围见[报告](showcase/computer-science/report.pdf)。 | 参考图引导的条件模型，原始动力学及部分参数尚未取得。[查看案例材料](showcase/control/reference-guided-package.zip)。 |

### 神经科学与认知科学案例封面

<table>
<tr><th width="50%">神经科学：单细胞分析</th><th width="50%">认知科学：艺术与感知</th></tr>
<tr><td width="50%"><a href="showcase/media/neuroscience-poster.png"><img src="showcase/media/neuroscience-poster.png" width="400" alt="神经科学案例封面"></a></td><td width="50%"><a href="showcase/media/cognitive-science-poster.png"><img src="showcase/media/cognitive-science-poster.png" width="400" alt="认知科学案例封面"></a></td></tr>
<tr><td>项目提供的源数据重绘与部分队列探索性重算展示，复现范围见海报。</td><td>项目提供的行为与 EEG/ERP 论文案例展示，复现范围见海报。</td></tr>
</table>

这两张封面属于项目展示素材，不能作为独立性能评测；相应案例的完整报告和代码目前尚未放入仓库。第三方内容仍适用各自条款，见[素材说明](showcase/#material-and-licensing-notes--素材与许可)。

### 全部学科与案例

| 学科 | 案例与素材 |
| --- | --- |
| 测绘工程 | 点云配准：[对照材料包](showcase/surveying/comparison-package.zip) |
| 机械工程 | 轴承故障诊断：[报告](showcase/mechanical/report.pdf) |
| 集成电路 | 电路重绘与条件仿真：[报告](showcase/integrated-circuits/report.pdf) |
| 通信工程 | 无人机通信轨迹：[报告](showcase/communications/report.pdf) |
| 控制工程 | 参考图重建：[材料包](showcase/control/reference-guided-package.zip) |
| 生物医学工程 | 糖蛋白质组学计算：[报告](showcase/biomedical-engineering/report.pdf) |
| 计算机 | 时间序列预测：[报告](showcase/computer-science/report.pdf) |
| 电气工程 | 微电网谐波功率仿真：[报告](showcase/electrical-engineering/report.pdf) |
| 电子科学与技术 | 类脑电路：[报告](showcase/electronics/report.pdf) |
| 金融学 | 实验资产市场：[报告](showcase/finance/report.pdf) |
| 临床医学 | 公开数据死亡率分析：[报告](showcase/clinical-medicine/report.pdf) |
| 遥感测绘环境 | 城市绿地降温：[报告](showcase/remote-sensing/report.pdf) |
| 流体仿真 | 液滴回弹：[报告](showcase/fluid-mechanics/report.pdf) |
| 航空航天 | 压缩流、冲击与声学：[报告](showcase/aerospace/report.pdf) |
| 化学 | 酶竞争网络：[报告](showcase/chemistry/report.pdf) |
| 可编辑图件 | Visio 原生文件：[示例](showcase/visio/editable-diagrams.vsdx) |

案例包含重绘、部分复现及条件仿真，具体方法和局限请查看各自材料。

### 视频与联系

- [在 B 站观看项目演示视频](https://space.bilibili.com/3707045870045338/upload/video)。
- 邮箱：[2180785192@qq.com](mailto:2180785192@qq.com) · [xiuneng0@gmail.com](mailto:xiuneng0@gmail.com)

这是公开发布前草稿。将完整的 [`research-mentor`](research-mentor/) 文件夹（或从 [预发布 ZIP](research-mentor-skill-preview.zip) 解压）复制到客户端配置的 skills 目录，并按客户端说明刷新；保留参考资料和脚本。核心内容主要为中文，跨客户端兼容性尚未系统测试。

项目级安装位置可参考：Codex 的 `.agents/skills/`，以及 Claude Code 的 `.claude/skills/`。安装后开启新会话，并参考 [Codex 安装说明](https://developers.openai.com/api/reference/cli)和 [Claude Code 文档](https://code.claude.com/docs/en/skills)。安装前请阅读 skill 指令和需要运行的脚本。

试用示例：

- 研究设计：“审查以下研究方案，列出假设、证据缺口和下一步验证计划。”
- 审稿回复：“基于审稿意见和稿件片段，逐条整理回复、修改位置及仍需补充的证据；不要编造分析或引用。”
- 科研图表：“依据我提供的数据规划可复现图件包，列出脚本、数据字典、假设和检查项；示例数据明确标注为合成数据。”

这些提示只是使用示例，不是性能评测结果；实际输出取决于模型、输入资料和可用工具。

浏览[跨学科演示材料](showcase/)：涵盖研究、仿真与可编辑图件。报告由项目提供，需结合各自的复现范围和限制阅读，不能视为独立性能评测。

研究者需独立核查引用、计算和结论；合成数据必须明确标注。项目 skill 和原创文档采用 [MIT 许可证](LICENSE)；演示材料中的第三方图件、数据和软件适用各自条款，详见[素材说明](showcase/)。[English](README.md)
