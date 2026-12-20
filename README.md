# 科研导师 Research Mentor

**面向科研与工程创新的 AI 研究系统**

从研究问题到可信成果，贯穿理论、实验、验证与学术表达。

> **让初学者拥有专业的研究方法，让专业人士突破研究效率的上限。**

**Research Mentor — AI Research & Engineering Copilot**

*From research questions to verified results.*

本仓库提供 **Public Preview（公开预览版）**，包括可安装的 Skill、部分工作流、脚本与案例。研究设计、证据核查、论文修改和可复现绘图可从预览版开始。仿真和实验执行依赖相应软件、环境与研究数据。主要参考资料为中文，另有英文工作流和可运行示例。英文代理表现仍待系统评估。

[快速开始](#快速开始) · [运行 ONERA M6 示例](research-mentor/examples/onera-m6/) · [目标用户](#目标用户) · [核心功能](#核心功能) · [重点案例](#重点案例aeroshock) · [产物示例](#产物示例) · [公开预览版](#公开预览版与完整工作流) · [浏览案例](#浏览案例展厅) · [项目官网](https://xiuneng0-collab.github.io/research-mentor-skill/) · [B 站视频](https://space.bilibili.com/3707045870045338/upload/video) · [English](README.en.md)

![Research Mentor / 科研导师 — research workflow cover](showcase/media/research-mentor-cover-v3.png)

## 目录

- [快速开始与安装](#快速开始) · [目标用户](#目标用户) · [核心功能](#核心功能) · [后续评测](#后续能力开发与评测)
- [B 站视频演示](#b-站视频演示) · [抖音账号](#抖音账号)
- [分子动力学：六组仿真](#分子动力学六组仿真演示)
- [重点案例：AeroShock](#重点案例aeroshock) · [产物示例](#产物示例)
- [公开预览版与完整工作流](#公开预览版与完整工作流)
- [学科与软件](#学科与软件)
- [生信图件与论文复现](#生信图件与论文复现) · [浏览案例展厅](#浏览案例展厅) · [全部学科与案例](#全部学科与案例)
- [视频与联系方式](#视频与联系方式) · [许可与来源](#许可与来源) · [English](README.en.md)

## 快速开始

**先跑一个工程案例。** 解压[公开预览版 ZIP](research-mentor-skill-preview.zip)，在包含 `research-mentor/` 的目录运行下列命令，需 Python 3.10+。

```sh
python research-mentor/examples/onera-m6/verify.py --output report.json
```

脚本读取已保存的 SU2 预测，并从 NASA Glenn 档案下载风洞测压表。预期匹配 **270/271 个测点**，压力系数总体 RMSE 为 **0.15165**。它会另列翼尖误差和未配对点。 [案例说明和离线用法](research-mentor/examples/onera-m6/)

**在客户端使用科研导师。** 按[安装指南](INSTALL.md)把 Skill 安装到 Codex 或 Claude Code，在项目中开新会话，提供 `report.json` 路径。

> 使用科研导师核对这份 ONERA M6 报告。解释总体误差、偏差最大的截面和未配对点，写一句可放入论文结果段的表述，并给出两条后续验证建议。

如果要审查研究设计，直接给出研究问题、拟用方法、已有证据和约束，请 Skill 输出可行性诊断、证据缺口和三个下一步核查事项。

## 目标用户

| 用户群体 | 核心需求 |
| --- | --- |
| 本科生、研究生 | 科研入门、论文复现、毕业论文 |
| 博士生、博士后 | 高难度攻关、理论突破、创新验证 |
| 高校教师 | 研究方向探索、基金申报、论文评审 |
| 科研院所研究人员 | 跨学科研究、复杂建模、成果验证 |
| 企业研发工程师 | 算法优化、工程仿真、技术攻关 |
| 在职科研人员 | 提高效率、补充专业知识、成果转化 |
| 课题组、研发团队 | 科研质量管理、经验传承、独立验收 |

## 核心功能

| 核心能力 | 如何支持科研与工程创新 |
| --- | --- |
| **科研洞察** | 从文献、工程需求和已有结果中定位值得解决的问题，梳理研究缺口、可用数据、方法和资源约束。 |
| **创新攻关** | 比较候选方案和基线，设计最小验证，根据不利结果调整假设或研究路线。 |
| **理论推导** | 梳理数学模型、假设和证明义务，逐步审查推导，围绕可疑结论搜索反例。 |
| **工程实践** | 协助实现和核对代码，整理仿真配置、求解记录和论文复现流程，并设计能区分不同解释的实验。 |
| **科研表达** | 从已有证据组织论文、学位论文、基金材料、技术报告、科研图表和审稿回复。 |
| **独立验证** | 区分建模与验收，复算关键数值，核对来源、实验条件、误差和反证，给出可追溯的验收记录。 |
| **知识沉淀** | 把验证过的方法、配置和失败原因整理成可复用脚本、模板与案例，让团队能沿同一证据继续工作。 |

可从当前任务进入对应环节。公开版支持的入口、外部软件依赖与已有案例见 [Skill 指令](research-mentor/SKILL.md)、[学科与软件](#学科与软件)和[公开预览版范围](#公开预览版与完整工作流)。

## 重点案例：AeroShock

![Mach 5.93 压力、密度和温度场动态预览](showcase/media/aeroshock-fields.gif)

- **研究任务：** 研究名义几何下的 Mach 5.93 流场，并将选定流场和压力结果与 NASA-TM-84489 图版对照。
- **项目工作流：** 项目报告记录了三维数值计算、场数据读回和图版对照。现有材料没有区分哪些步骤由科研导师或人工完成，因此不能据此归因具体 Skill 功劳。OpenFOAM 负责数值求解；原视频标注使用 ParaView 提取与展示场数据。Skill 本身不求解流场。
- **可查看产物：** [项目报告](showcase/aerospace/report.pdf)包含对照图、数值检查和状态表；可观看[原始流场视频](showcase/media/aeroshock-fields.mp4)。报告提及归档的运行文件和日志，但本仓库未单独提供这些文件。
- **验证状态：** 报告记载了三档网格、半 CFL 续算及对 NASA 图版读点的条件性对照；参考压力、测点归属与逐点实验数据仍待核实，NASA 定量验证为 **REVIEW_REQUIRED（需复核）**，渐近收敛和独立实验仍待完成。

报告将 Mach 5.93 算例与独立的 Mach 4 返回舱算例区分开；仿真运行或图像相似不能单独证明物理验证。展厅另有[尾流视频](showcase/media/aeroshock-wake.mp4)和[动图预览](showcase/media/aeroshock-wake.gif)。

## 工程热物理：稀薄气体传热论文复现

![稳态 PINN 温度分布、训练损失与解析解对照](showcase/thermal-physics/steady-pinn.png)

基于 Rhie 等发表于 *Applied Thermal Engineering* 的论文，使用作者公开代码开展稀薄气体传热正反问题的部分复现与独立核验。[论文 DOI](https://doi.org/10.1016/j.applthermaleng.2025.127104) · [作者代码](https://github.com/SHRhie/Rarefied_heat_transfer_PINN)

- **已完成：** 作者公开稳态 PINN 类的本机重训，以及解析解、瞬态有限差分和部分反问题的条件性计算。上图为本机稳态训练结果；圆柱表面由一维温度映射生成。
- **结果与边界：** 10,000 个评估点上，稳态预测与该类解析解最大温差约 0.00113 K；训练损失轨迹与原文不同。图件覆盖 16/17 仅表示至少有部分本机图形，不能视为全文数值复现率。
- **尚待核验：** 论文原始逐点数据、部分工况、附录的其余 CPU 训练与 GPU 对照；瞬态早期和部分条件计算存在明显差异。该案例不能据此宣称全文复现达到 80%。

## 分子动力学：六组仿真演示

六组动图由项目提供的本机计算轨迹制作，覆盖纳米压痕、相分离、水分子、石墨烯断裂、金纳米颗粒和液滴碰撞。动画为网页预览，点击视频链接可观看转码版本。

| 单晶铜纳米压痕 · 81,920 原子 | 气液相分离 · 1,048,576 粒子 |
| --- | --- |
| ![单晶铜纳米压痕仿真](showcase/molecular-dynamics/01_Cu.gif) | ![气液相分离仿真](showcase/molecular-dynamics/02_LJ.gif) |
| [观看视频](showcase/molecular-dynamics/01_Cu.mp4) | [观看视频](showcase/molecular-dynamics/02_LJ.mp4) |

| 液态水分子运动 · 172,992 原子 | 石墨烯裂纹扩展 · 27,636 原子 |
| --- | --- |
| ![液态水分子运动仿真](showcase/molecular-dynamics/03_Water.gif) | ![石墨烯裂纹扩展仿真](showcase/molecular-dynamics/04_Graphene.gif) |
| [观看视频](showcase/molecular-dynamics/03_Water.mp4) | [观看视频](showcase/molecular-dynamics/04_Graphene.mp4) |

| 金纳米颗粒升温 · 92,055 原子 | 双液滴正面碰撞 · 1,423,906 粒子 |
| --- | --- |
| ![金纳米颗粒升温仿真](showcase/molecular-dynamics/05_Au.gif) | ![双液滴正面碰撞仿真](showcase/molecular-dynamics/06_Drops.gif) |
| [观看视频](showcase/molecular-dynamics/05_Au.mp4) | [观看视频](showcase/molecular-dynamics/06_Drops.mp4) |

项目报告说明，这些是具体模型与参数下的数值算例；部分为文献引导的条件模拟，并非论文全部实验的逐图复现。每个生产工况使用一条轨迹，尚无独立轨迹间置信区间；动画颜色和光照用于可视化，不能单独证明物理结论。公开版此处提供转码后的展示媒体，不包含原始轨迹及完整工程。

## 生信图件与论文复现

涵盖 Bulk RNA、单细胞与空间组学、细胞通讯、虚拟敲除和孟德尔随机化等方向。以下 **30 张**是项目提供的图件展示；图形参考科研论文排版，并不代表 Nature 官方认证或完整论文复现。其余 12 张 NHANES 与 SEQUOIA 图件的公开展示授权仍在核查。

数据和证据层级包括作者结果重绘、条件性重算及探索性分析。细胞通讯和虚拟敲除图为模型推断，不等于实验验证；分类与关联图不可直接用于临床。具体数据、论文来源和方法限制见[图件来源与说明](showcase/bioinformatics/)；科研人员需独立核查。点击下方类别可展开原始图件。

| 结核差异表达 | 皮肤单细胞 UMAP |
| --- | --- |
| ![结核差异表达火山图](showcase/bioinformatics/fig-02.png) | ![皮肤单细胞 UMAP 与聚类图](showcase/bioinformatics/fig-42.png) |
| 两种模型下的差异表达比较。 | 已有标签与条件性重聚类，非完整皮肤图谱。 |

| 细胞通讯网络 | 虚拟敲除与敏感性 |
| --- | --- |
| ![皮肤细胞通讯完整环形网络图](showcase/bioinformatics/fig-14.png) | ![TNIK 虚拟敲除多面板图](showcase/bioinformatics/fig-01.png) |
| 细胞群之间的模型推断通讯。 | 外部网络、扰动排名与随机种子敏感性。 |

<details>

<summary><strong>Bulk RNA 差异表达（7 张）</strong></summary>

| **图 02：结核差异表达火山图（视觉升级）** | **图 34：结核论文 Fig. 2b 结果复算图** |
| --- | --- |
| ![图 02：结核差异表达火山图（视觉升级）](showcase/bioinformatics/fig-02.png) | ![图 34：结核论文 Fig. 2b 结果复算图](showcase/bioinformatics/fig-34.png) |
| 比较两个差异分析模型的基因效应和显著性。 | 基于作者公开数据重算 DESeq2 结果并绘图。 |

| **图 35：结核差异表达火山图：模型比较** | **图 33：结核患者留一分类探索图** |
| --- | --- |
| ![图 35：结核差异表达火山图：模型比较](showcase/bioinformatics/fig-35.png) | ![图 33：结核患者留一分类探索图](showcase/bioinformatics/fig-33.png) |
| 比较未配对和患者调整模型的差异表达。 | 患者留一的新分析，未外部验证，不是临床诊断模型。 |

| **图 05：ALS 显著差异基因火山图** | **图 07：ALS 外部队列条件分析火山图** |
| --- | --- |
| ![图 05：ALS 显著差异基因火山图](showcase/bioinformatics/fig-05.png) | ![图 07：ALS 外部队列条件分析火山图](showcase/bioinformatics/fig-07.png) |
| 基于已提供结果表重绘显著基因，具体筛选范围见项目说明。 | 对公开外部数据做条件性差异分析，未运行作者训练模型。 |

| **图 06：ALS 分类模型 AUC 汇总** |  |
| --- | --- |
| ![图 06：ALS 分类模型 AUC 汇总](showcase/bioinformatics/fig-06.png) |  |
| 汇总可获得的作者结果，不等于模型重新训练。 |  |

</details>

<details>

<summary><strong>单细胞与空间定位（7 张）</strong></summary>

| **图 42：皮肤单细胞 UMAP 与聚类图** | **图 04：皮肤单细胞 UMAP（视觉升级）** |
| --- | --- |
| ![图 42：皮肤单细胞 UMAP 与聚类图](showcase/bioinformatics/fig-42.png) | ![图 04：皮肤单细胞 UMAP（视觉升级）](showcase/bioinformatics/fig-04.png) |
| 已有标签与条件性重聚类的同一 UMAP；非完整皮肤图谱。 | 用作者已有标签展示条件性计算的单细胞降维结果。 |

| **图 41：皮肤细胞标记基因的患者级表达图** | **图 26：三平台 t-SNE 坐标重算比较** |
| --- | --- |
| ![图 41：皮肤细胞标记基因的患者级表达图](showcase/bioinformatics/fig-41.png) | ![图 26：三平台 t-SNE 坐标重算比较](showcase/bioinformatics/fig-26.png) |
| 每条线连接同一患者，按基因分别使用纵轴范围。 | 从作者提供的 PCA 坐标重新计算 t-SNE。 |

| **图 25：scDEED 图 10 十二面板重绘** | **图 10：脑组织空间点位与组织切片叠加** |
| --- | --- |
| ![图 25：scDEED 图 10 十二面板重绘](showcase/bioinformatics/fig-25.png) | ![图 10：脑组织空间点位与组织切片叠加](showcase/bioinformatics/fig-10.png) |
| 使用作者公开坐标和标签重绘；图上 ARI 为论文值。 | 空间点位和已有注释叠加在组织图像上。 |

| **图 11：脑组织空间转录组点位图** |  |
| --- | --- |
| ![图 11：脑组织空间转录组点位图](showcase/bioinformatics/fig-11.png) |  |
| 展示各空间点位及已有类别标签。 |  |

</details>

<details>

<summary><strong>细胞通讯与蛋白网络（7 张）</strong></summary>

| **图 14：皮肤细胞通讯完整环形网络图（新版）** | **图 12：皮肤细胞通讯环形网络图** |
| --- | --- |
| ![图 14：皮肤细胞通讯完整环形网络图（新版）](showcase/bioinformatics/fig-14.png) | ![图 12：皮肤细胞通讯环形网络图](showcase/bioinformatics/fig-12.png) |
| 皮损样本的 118 条非零推断连线，含 11 条自通讯；线宽对应总通讯权重，节点大小对应细胞数。 | 展示筛选后较强的细胞群间通讯；连线是模型推断。 |

| **图 13：皮肤细胞通讯强度热图** | **图 09：脑空间细胞通讯网络比较** |
| --- | --- |
| ![图 13：皮肤细胞通讯强度热图](showcase/bioinformatics/fig-13.png) | ![图 09：脑空间细胞通讯网络比较](showcase/bioinformatics/fig-09.png) |
| 比较细胞群之间的推断通讯强度。 | 比较作者保存结果与历史模型重算结果；两者在数值核对精度内一致。 |

| **图 08：空间通讯网络重拟合差异** | **图 38：TNIK 条件模型 STRING 蛋白网络** |
| --- | --- |
| ![图 08：空间通讯网络重拟合差异](showcase/bioinformatics/fig-08.png) | ![图 38：TNIK 条件模型 STRING 蛋白网络](showcase/bioinformatics/fig-38.png) |
| 比较重新拟合 SCT 后的通讯网络结果。 | 外部 STRING 关联及模块；TNIK 在所选网络中孤立。 |

| **图 39：TNIK 事后补入基因的 STRING 网络** |  |
| --- | --- |
| ![图 39：TNIK 事后补入基因的 STRING 网络](showcase/bioinformatics/fig-39.png) |  |
| 事后加入指定基因后的外部网络，不属于独立复现验证。 |  |

</details>

<details>

<summary><strong>虚拟敲除与敏感性分析（5 张）</strong></summary>

| **图 01：TNIK 虚拟敲除多面板图（视觉升级）** | **图 40：TNIK 虚拟敲除预测网络** |
| --- | --- |
| ![图 01：TNIK 虚拟敲除多面板图（视觉升级）](showcase/bioinformatics/fig-01.png) | ![图 40：TNIK 虚拟敲除预测网络](showcase/bioinformatics/fig-40.png) |
| 外部蛋白网络、预测扰动排名和随机种子敏感性。 | 2000 基因条件模型，连线为模型权重，不证明真实调控。 |

| **图 37：TNIK 不同随机种子的基因排名比较** | **图 36：TNIK 原文可见节点与模型结果对照** |
| --- | --- |
| ![图 37：TNIK 不同随机种子的基因排名比较](showcase/bioinformatics/fig-37.png) | ![图 36：TNIK 原文可见节点与模型结果对照](showcase/bioinformatics/fig-36.png) |
| 相同数据和基因下改变随机种子，评估模型敏感性。 | 仅对人工辨认的原图可见节点进行对照，并非完整作者基因集。 |

| **图 17：骨密度 IVW 留一敏感性图** |  |
| --- | --- |
| ![图 17：骨密度 IVW 留一敏感性图](showcase/bioinformatics/fig-17.png) |  |
| 依次去除工具变量，查看估计变化。 |  |

</details>

<details>

<summary><strong>孟德尔随机化与人群统计（4 张）</strong></summary>

| **图 19：新生儿蛋白与 1 型糖尿病 Wald 森林图** | **图 16：骨密度遗传工具散点图** |
| --- | --- |
| ![图 19：新生儿蛋白与 1 型糖尿病 Wald 森林图](showcase/bioinformatics/fig-19.png) | ![图 16：骨密度遗传工具散点图](showcase/bioinformatics/fig-16.png) |
| 利用作者提供的单 SNP 数据复算效应和区间。 | 按作者源数据重绘遗传工具效应及估计线。 |

| **图 15：骨密度孟德尔随机化方法比较** | **图 18：BMI 与 2 型糖尿病遗传效应散点图** |
| --- | --- |
| ![图 15：骨密度孟德尔随机化方法比较](showcase/bioinformatics/fig-15.png) | ![图 18：BMI 与 2 型糖尿病遗传效应散点图](showcase/bioinformatics/fig-18.png) |
| 比较本地重算的估计；原文 GSMR 未重跑。 | 按作者结果表重绘；未重新完成完整 MR 模型。 |

</details>

## 产物示例

### 一次有证据边界的修改

**示意示例**：依据 AeroShock 报告的证据与局限编写，不是取自真实稿件的修改记录，也不是已记录的 Skill 输出。

| 修改前：证据不足的推断 | 修改后：与证据一致的表述 |
| --- | --- |
| “仿真与 NASA 图版一致，证明模型已得到验证。” | “仿真在推算参考压力条件下与 NASA 图版读点进行了对照。定量一致性仍需复核；测点归属、参考压力、逐点实验数据、收敛性和独立验证仍需检查。” |

**查看实际材料：** [AeroShock 报告](showcase/aerospace/report.pdf)包含流场图、条件对照、已报告的检查和待验证事项；[控制工程材料包](showcase/control/reference-guided-package.zip)包含参考图引导重建及审计材料。这些是项目提供的材料，并非对 Skill 的独立评测。

## 公开预览版与完整工作流

| 范围 | 可以查看的内容 |
| --- | --- |
| 本仓库已提供 | [可安装 Skill](research-mentor/)、参考资料和脚本，涵盖研究设计预检、证据审查、论文修改和可复现图件规划；部分脚本或工作流需要 Python、绘图库或其他软件。 |
| 案例材料已展示 | [AeroShock 报告和视频](#重点案例aeroshock)记录仿真工作流；[跨学科展厅](showcase/)提供项目报告、部分复现和演示材料。这些材料本身不能证明具体步骤由 Skill 完成。 |
| 完整工作流 | 独立完整版的能力范围及新增能力的成果证据**待维护者确认**；本表暂不宣称未经确认的完整版能力。 |

地质学路线引用的独立 Skill 不在本仓库中；图件脚手架命令以 Skill 目录为相对路径。研究者需核查来源、计算、授权与结论，合成数据应明确标注。结果受模型、输入、可用工具和人工审查影响。

## 后续能力开发与评测

后续评测将覆盖科研初学者、资深研究人员、高校教师和工程师，按角色设置任务。入门任务看能否独立跑通和解释结果，资深任务看理论与证据审查，高校场景看研究设计与评审，工程场景看复算与验收。在任务、模型、工具与预算可比的条件下，分别报告以下五项。

| 评测维度 | 关注的结果 |
| --- | --- |
| **科研门槛** | 用户能否从理解任务、准备输入到跑通首个可核对结果。 |
| **研究深度** | 是否识别关键假设，给出有依据的推导、方法判断和反例。 |
| **创新能力** | 能否提出可证伪的方案，并用对照实验区分竞争解释。 |
| **工程可靠性** | 结果能否复跑，证据能否追溯，故障和误差是否如实报告。 |
| **时间成本** | 达到同一交付标准所用的时间、人工复核和工具资源。 |

## 浏览案例展厅

**证据类型：**“过程记录”链接已有视频或工作流报告；“部分复现”指有范围限制的对照或复跑；“展示案例”指项目提供的示意、图件或条件模型。它们均不代表独立验证。[ONERA M6 风洞测压核验](research-mentor/examples/onera-m6/)可独立运行，范围是使用已保存的预测与公开测点复算误差。

[观看 AeroShock 尾流视频](showcase/media/aeroshock-wake.mp4) · [动图预览](showcase/media/aeroshock-wake.gif) · [完整案例索引](showcase/)

### 案例封面

以下海报属于**展示案例**，包含示意图和项目报告结果；具体方法、证据和局限请查看所链接的报告。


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
<tr><td width="50%" valign="top"><a href="showcase/media/neuroscience-poster.png"><img src="showcase/media/neuroscience-poster.png" width="600" alt="神经科学案例封面"></a></td><td width="50%" valign="top"><a href="showcase/media/cognitive-science-poster.png"><img src="showcase/media/cognitive-science-poster.png" width="600" alt="认知科学案例封面"></a></td></tr>
<tr><td>项目提供的源数据重绘与部分队列探索性重算展示，复现范围见海报。</td><td>项目提供的行为与 EEG/ERP 论文案例展示，复现范围见海报。</td></tr>
</table>

这两张封面属于项目展示素材，不能作为独立性能评测；相应案例的完整报告和代码目前尚未放入仓库。第三方内容仍适用各自条款，见[素材说明](showcase/#material-and-licensing-notes--素材与许可)。

### 全部学科与案例

| 学科 | 案例与素材 | 证据类型 |
| --- | --- | --- |
| 测绘工程 | 点云配准：[对照材料包](showcase/surveying/comparison-package.zip) | 部分复现 |
| 机械工程 | 轴承故障诊断：[报告](showcase/mechanical/report.pdf) | 部分复现 |
| 集成电路 | 电路重绘与条件仿真：[报告](showcase/integrated-circuits/report.pdf) | 部分复现 |
| 通信工程 | 无人机通信轨迹：[报告](showcase/communications/report.pdf) | 展示案例 |
| 控制工程 | 参考图重建：[材料包](showcase/control/reference-guided-package.zip) | 展示案例 |
| 生物医学工程 | 糖蛋白质组学计算：[报告](showcase/biomedical-engineering/report.pdf) | 部分复现 |
| 计算机 | 时间序列预测：[报告](showcase/computer-science/report.pdf) | 部分复现 |
| 电气工程 | 微电网谐波功率仿真：[报告](showcase/electrical-engineering/report.pdf) | 展示案例 |
| 电子科学与技术 | 类脑电路：[报告](showcase/electronics/report.pdf) | 部分复现 |
| 金融学 | 实验资产市场：[报告](showcase/finance/report.pdf) | 部分复现 |
| 临床医学 | 公开数据死亡率分析：[报告](showcase/clinical-medicine/report.pdf) | 部分复现 |
| 遥感测绘环境 | 城市绿地降温：[报告](showcase/remote-sensing/report.pdf) | 部分复现 |
| 流体仿真 | 液滴回弹：[报告](showcase/fluid-mechanics/report.pdf) | 部分复现 |
| 航空航天 | 压缩流、冲击与声学：[报告](showcase/aerospace/report.pdf) | 过程记录 |
| 化学 | 酶竞争网络：[报告](showcase/chemistry/report.pdf) | 展示案例 |
| 可编辑图件 | Visio 原生文件：[示例](showcase/visio/editable-diagrams.vsdx) | 展示案例 |

案例包含重绘、部分复现及条件仿真，具体方法和局限请查看各自材料。


## 学科与软件

科研导师是工作流指令，**不是内置这些软件的独立平台**。它可以协助梳理模型与数据、编写或检查脚本、规划仿真、解释输出并组织验证记录；实际运行取决于客户端能否访问软件、命令行、接口或桌面环境，也取决于版本、许可证和硬件。下面的“案例材料”表示仓库报告或演示提及的工具，不代表所有版本都已验证或已实现自动控制。

| 学科与任务 | 可考虑的软件及用途 | 现有案例与边界 |
| --- | --- | --- |
| 航空航天与压缩流 | **OpenFOAM**：流动求解；**ParaView**：流场可视化；**Python**：数据处理与核验；**ExactPack**：解析基准。 | [航空航天报告](showcase/aerospace/report.pdf)记录 OpenFOAM v2512 原生运行和 ParaView 后处理；NASA 定量对照仍需复核。报告中的 ANSYS 许可检查未通过，不能视为已完成 ANSYS 仿真。 |
| 流体力学与液滴 | **Basilisk**：流体数值模拟；**MATLAB / Python**：模型计算、对照和绘图。 | [液滴案例报告](showcase/fluid-mechanics/report.pdf)提供模型、图件对照和复现范围；是否能运行取决于环境和输入。 |
| 机械与计算力学 | **Python**：振动数据处理、机器学习及图表；需要时结合相应求解器与前后处理工具。 | [轴承故障诊断报告](showcase/mechanical/report.pdf)为部分复现，包含数据划分和实验完成度限制；不能据此声称已完成机械动力学建模。 |
| 控制工程 | **MATLAB / Simulink**：控制模型与动态系统仿真；**Python**：数值计算与可视化；**Visio**：控制框图。 | [控制案例材料包](showcase/control/reference-guided-package.zip)提供参考图引导的重建与审计文件；MATLAB / Simulink 在此行为常用选择，不代表该案例使用了它们。 |
| 电气与能源系统 | **MATLAB / Simulink**：微电网与电力电子模型；**Visio**：系统拓扑；**Python**：结果处理。 | [电气工程报告](showcase/electrical-engineering/report.pdf)记录条件性微电网仿真，具体版本、参数和结果以报告为准。 |
| 集成电路与 EDA | **ngspice**：电路仿真；**Python**：参数处理与结果对照；**Visio**：电路拓扑重绘。 | [集成电路报告](showcase/integrated-circuits/report.pdf)包含条件仿真与图形对照，参数及结果和原文存在差异。 |
| 电子科学与类脑计算 | **LTspice**：电路仿真；**Python**：数据处理、波形对照与图表。 | [电子科学报告](showcase/electronics/report.pdf)记录电路复跑与条件模型；材料中仍有假设，独立器件实测待开展。 |
| 通信与测绘 | **Python**：轨迹、数据处理和绘图；**Visio**：系统结构图；空间数据任务可按需选用 GIS 工具。 | [通信报告](showcase/communications/report.pdf)与[测绘材料包](showcase/surveying/comparison-package.zip)展示图形对照；Python 和 GIS 在此为可考虑的选择，并非全部已验证的软件接口。 |
| 计算机与人工智能 | **Python**：模型训练、数据处理和结果评估；相应深度学习框架按论文代码和环境选择。 | [SparseTSF 案例报告](showcase/computer-science/report.pdf)记录时间序列预测对照；框架、硬件和运行环境应按项目实际核对。 |
| 遥感与环境 | **ArcGIS Pro**：空间处理、分析与制图；**Python**：指标计算和数据分析。 | [城市降温报告](showcase/remote-sensing/report.pdf)基于作者预处理数据；不等于重新执行全部原始遥感影像获取与预处理。 |
| 生物医学工程 | **Python**：质谱数据处理与图表；**DIA-NN**：相关质谱数据提取流程。 | [OxoScan-MS 报告](showcase/biomedical-engineering/report.pdf)基于公开提取矩阵及导出数据计算；报告提及 DIA-NN，不能据此推断已从原始采集文件重新运行全部流程。 |
| 临床医学与公共卫生 | **R / Python**：统计分析、建模和绘图；具体方法应根据数据、方案和研究规范选择。 | [临床研究报告](showcase/clinical-medicine/report.pdf)为公开数据条件性分析，存在模型与数据局限；软件在此为常用选择，不代表已验证临床用途。 |
| 金融与经济 | **Stata / Python**：实验数据处理、统计复算和图形对照。 | [金融报告](showcase/finance/report.pdf)记录基于作者数据的检验与计算；以报告内覆盖范围为准。 |
| 化学与材料 | **Python / R**：公开数据处理、数值模型和统计绘图；实验软件和仪器按具体实验选择。 | [化学案例报告](showcase/chemistry/report.pdf)基于公开数据和代码进行计算对照，未重新开展湿实验；上述软件为可考虑的通用工具。 |
| 论文与科研图件 | **Word / LaTeX**：稿件与排版；**Python**：数据图表；**Visio**：可编辑工程框图。 | [Skill 指令](research-mentor/SKILL.md)包含论文修改、图件和 Visio 工作流；[Visio 示例](showcase/visio/editable-diagrams.vsdx)为原生文件。实际编辑与导出需要对应软件或可用接口。 |

**使用时请提供**学科和研究目标、操作系统、软件名称与版本、可用许可证、输入文件及期望产物。对于商业软件、GPU 计算或受限数据，还需具备相应访问条件；成功生成图形或运行脚本不等于验证了科研结论。

## B 站视频演示

[![B 站视频主页截图，展示三条科研演示视频封面](showcase/media/bilibili-video-showcase.png)](https://space.bilibili.com/3707045870045338/upload/video)

点击上方视频封面，进入 **「泽霖同学-ai」B 站主页**选择播放。截图中的视频包括材料信息学科研作业、研究生科研进阶课，以及 AI 科研助手的论文、投稿和绘图演示。

## 抖音账号

**修能** · 抖音号：**`zelintongxue`**。可在抖音搜索该账号，查看科研 Skill 相关内容。下图为账号页面截图，作品及显示数据以抖音实时页面为准。

![修能的抖音账号页面与作品展示](showcase/media/douyin-profile.png)

## 视频与联系方式

- [B 站：观看科研导师项目演示视频](https://space.bilibili.com/3707045870045338/upload/video)。
- 邮箱：[2180785192@qq.com](mailto:2180785192@qq.com) · [xiuneng0@gmail.com](mailto:xiuneng0@gmail.com)

## 许可与来源

项目 Skill 和原创文档采用 [MIT 许可证](LICENSE)。维护者已确认所提供的展示素材具有公开再分发授权。报告和海报可能包含第三方论文图件、数据或软件，它们仍适用各自的署名及再使用条款；MIT 不改变这些权利。详见[素材与许可说明](showcase/#material-and-licensing-notes--素材与许可)和各报告中的来源。
