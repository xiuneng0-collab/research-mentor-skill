# Research Mentor

![Research Mentor / 科研导师 — research workflow cover](showcase/media/research-mentor-cover-v3.png)

**An AI research workflow for engineering and applied science.**

Plan studies, check research evidence, document simulation and reproduction workflows, and turn results into figures and manuscript revisions.

This repository is a **Public Preview** with selected workflows, scripts, and case studies. It is an agent skill, not a standalone solver. The core instructions and most references are in Chinese; English-language performance has not been systematically evaluated.

[Quick Start](#quick-start) · [Featured Case](#featured-case-aeroshock) · [Example Outputs](#example-outputs) · [Public Preview](#public-preview-and-full-workflow) · [Explore a Case](#explore-the-showcase) · [Bilibili Videos](https://space.bilibili.com/3707045870045338/upload/video) · [中文说明](README.md)

▶ **[Watch our research demonstrations on Bilibili](https://space.bilibili.com/3707045870045338/upload/video)** — visit our video channel for Chinese-language demonstrations and research walkthroughs.

## Contents

- [Quick Start and installation](#quick-start)
- [Bilibili videos](#video-demonstrations-on-bilibili) · [Douyin account](#douyin-account)
- [Featured case: AeroShock](#featured-case-aeroshock) · [Example outputs](#example-outputs)
- [Public Preview and full workflow](#public-preview-and-full-workflow)
- [Explore the showcase](#explore-the-showcase) · [All fields and examples](#all-fields-and-examples)
- [Videos and contact](#videos-and-contact) · [License and attribution](#license-and-attribution) · [中文说明](README.md)

## Quick Start

1. Review the [skill instructions](research-mentor/SKILL.md) and scripts. Download this repository or the [Public Preview ZIP](research-mentor-skill-preview.zip).
2. Copy the complete `research-mentor` directory, including `SKILL.md`, `references/` and `scripts/`, to your client's skills directory. Documented project-level locations are `.agents/skills/` for Codex and `.claude/skills/` for Claude Code. Start a new session; see the [OpenAI installation reference](https://developers.openai.com/api/reference/cli) and [Claude Code skills documentation](https://code.claude.com/docs/en/skills). These paths are guidance, not a claim that every client or workflow has been tested.
3. Supply a real study plan and ask:

   ```text
   Use Research Mentor to review this study plan: [paste the research question, proposed methods, available evidence, and constraints]. Identify assumptions, feasibility risks, missing evidence, and three next validation steps. Distinguish confirmed facts from items that need checking; do not invent sources or results.
   ```

   Expected output: a study-design diagnosis, evidence gaps and next checks. This is a prompt to try, not a recorded benchmark; output depends on the model, inputs, tools and researcher review. See the [AeroShock case](#featured-case-aeroshock) for an existing recorded project workflow.

## Video demonstrations on Bilibili

[![Bilibili channel screenshot showing three research demonstration video covers](showcase/media/bilibili-video-showcase.png)](https://space.bilibili.com/3707045870045338/upload/video)

Explore videos on research workflows, material-informatics assignments and graduate research. This image is a screenshot of the video listing; click it to open the channel and choose a video. Videos are in Chinese.

## Douyin account

Find **修能** on Douyin by searching the account ID **`zelintongxue`**. The screenshot shows the account and its work; displayed counts and posts may change.

![Douyin account page and featured posts](showcase/media/douyin-profile.png)

## Featured Case: AeroShock

![Animated Mach 5.93 pressure, density and temperature fields](showcase/media/aeroshock-fields.gif)

- **Research task:** Examine Mach 5.93 flow around a nominal geometry and compare selected flow and pressure observations with the NASA-TM-84489 figure plates.
- **Project workflow:** The project reports a 3D numerical run, readback and figure-plate comparison. The supplied record does not identify which steps were performed by Research Mentor or by a person, so it does not establish a specific skill contribution. OpenFOAM performed the numerical solving; the source video identifies ParaView for field extraction and visualization. The skill itself does not solve the flow.
- **Outputs:** Inspect the [project report](showcase/aerospace/report.pdf), including comparison figures, numerical checks and status tables, and the [original field video](showcase/media/aeroshock-fields.mp4). The report mentions archived run files and logs, but those files are not separately included here.
- **Validation status:** The report describes three mesh levels and a half-CFL continuation and a conditional comparison with digitized NASA plates. Reference pressure, measurement identity and point-level experimental data remain unresolved; quantitative NASA validation is **REVIEW_REQUIRED**, and asymptotic convergence and independent experiment remain to be established.

The report distinguishes the Mach 5.93 case from the separate Mach 4 return-capsule case. A simulation or visual resemblance alone does not establish physical validation. See the [wake recording](showcase/media/aeroshock-wake.mp4) and [animated preview](showcase/media/aeroshock-wake.gif) in the showcase.

## Example Outputs

### See what changes

**Illustrative example**, written from the AeroShock report's stated evidence and limitations; it is not a recovered manuscript revision or a recorded agent output.

| Before: an unsupported inference | After: evidence-aligned statement |
| --- | --- |
| “The simulation matches the NASA figures, validating the model.” | “The simulation was compared with digitized NASA figure plates under an inferred reference pressure. Quantitative agreement remains under review; the measurement identity, reference pressure, point-level experimental data, convergence and independent validation require further checks.” |

**Open an actual artifact:** The [AeroShock report](showcase/aerospace/report.pdf) contains the field plots, conditional comparison, reported checks and open validation items. The [control case package](showcase/control/reference-guided-package.zip) contains reference-guided figure reconstruction and audit artifacts. These are project-supplied materials, not independently audited skill benchmarks.

## Public Preview and Full Workflow

| Scope | What is available to inspect |
| --- | --- |
| Available in this repository | The [installable skill](research-mentor/), guidance and scripts cover research design preflight, evidence review, manuscript revision and planning reproducible figures. Optional scripts and workflows may need Python, plotting packages or other software. |
| Demonstrated in case studies | [AeroShock report and recordings](#featured-case-aeroshock) document a simulation workflow; the [showcase](showcase/) provides project reports, partial reproductions and demonstration packages. These materials do not by themselves establish which tasks the skill performed. |
| Full workflow | A separate full-version scope and evidence of additional capabilities are **awaiting maintainer confirmation**. No unverified full-version capabilities are claimed here. |

The optional geology route refers to a separate skill not included in this repository. Figure scaffold commands are relative to the skill directory. Researchers must check source attribution, calculations, permissions and conclusions, and label synthetic data. Results depend on the host model, inputs, available tools and human review.

## Explore the Showcase

**Evidence labels:** *Recorded workflow* links to an existing recording or report of a workflow; *Partial reproduction* means a comparison or rerun with stated limits; *Illustrative demo* is a project-supplied example, diagram or conditional model. None implies independent verification. There is currently no case labeled *Runnable example*: independent execution instructions and required inputs have not been established for these showcases.

[Watch the AeroShock wake video](showcase/media/aeroshock-wake.mp4) · [View its animated preview](showcase/media/aeroshock-wake.gif) · [Full showcase index](showcase/)

### Case covers

The posters below are **Illustrative demos**: they combine illustrations with project-reported results. Follow each linked report for its specific methods, evidence and limitations.


| Multiphysics modeling | Urban green-space cooling |
| --- | --- |
| [![Project poster illustrating multiphysics workflows](showcase/media/multiphysics-poster.png)](showcase/media/multiphysics-poster.png) | [![Project poster illustrating an urban cooling study](showcase/media/urban-cooling-poster.png)](showcase/media/urban-cooling-poster.png) |
| Project-supplied overview of fluid flow, heat transfer, structural stress and combustion. | Project-supplied overview based on preprocessed published data; see the [remote-sensing report](showcase/remote-sensing/report.pdf). |

These posters combine illustrations and project-reported results; they are presentation materials, not independent validation. Explore the [full cross-disciplinary showcase](showcase/) for all available fields, reports, and licensing notes.

| Aerospace simulation | Fluid mechanics: drop rebound |
| --- | --- |
| [![Aerospace simulation poster](showcase/media/aerospace-poster.png)](showcase/aerospace/report.pdf) | [![Drop rebound poster](showcase/media/droplet-poster.png)](showcase/fluid-mechanics/report.pdf) |
| [Aerospace report](showcase/aerospace/report.pdf) | [Fluid mechanics report](showcase/fluid-mechanics/report.pdf) |

| Finance: experimental asset markets | Biomedical engineering: glycoproteomics |
| --- | --- |
| [![Finance reproduction poster](showcase/media/finance-poster.png)](showcase/finance/report.pdf) | [![Biomedical engineering poster](showcase/media/biomedical-poster.png)](showcase/biomedical-engineering/report.pdf) |
| [Finance report](showcase/finance/report.pdf) | [Biomedical engineering report](showcase/biomedical-engineering/report.pdf) |

### More engineering and AI covers

| Neuromorphic computing | Integrated circuits and EDA |
| --- | --- |
| [![Neuromorphic computing case-study cover](showcase/media/neuromorphic-poster.png)](showcase/electronics/report.pdf) | [![Integrated circuits and EDA case-study cover](showcase/media/integrated-circuits-poster.png)](showcase/integrated-circuits/report.pdf) |
| Author-data redraws, circuit reruns and conditional models; [read the report](showcase/electronics/report.pdf). | Circuit redraw and conditional simulations; parameters and results differ from the paper. [Read the report](showcase/integrated-circuits/report.pdf). |

| Computer science: SparseTSF forecasting | Control engineering: distributed predictive control |
| --- | --- |
| [![SparseTSF time-series forecasting case-study cover](showcase/media/sparsetsf-poster.png)](showcase/computer-science/report.pdf) | [![Distributed predictive control case-study cover](showcase/media/control-poster.png)](showcase/control/reference-guided-package.zip) |
| Project-supplied overview; [read the report](showcase/computer-science/report.pdf) for methods and scope. | Reference-guided conditional model; original dynamics and some parameters were unavailable. [View the case package](showcase/control/reference-guided-package.zip). |

### Neuroscience and cognitive science

<table>
<tr><th width="50%">Neuroscience: single-cell analysis</th><th width="50%">Cognitive science: art and perception</th></tr>
<tr><td width="50%" valign="top"><a href="showcase/media/neuroscience-poster.png"><img src="showcase/media/neuroscience-poster.png" width="600" alt="Neuroscience case-study cover"></a></td><td width="50%" valign="top"><a href="showcase/media/cognitive-science-poster.png"><img src="showcase/media/cognitive-science-poster.png" width="600" alt="Cognitive science case-study cover"></a></td></tr>
<tr><td>Project-supplied source-data redraw and exploratory partial cohort reanalysis; see the poster for scope.</td><td>Project-supplied behavioral and EEG/ERP paper examples; see the poster for scope.</td></tr>
</table>

These covers are project-supplied presentation materials, not independent benchmarks; the underlying case reports and code for these two posters are not included in this repository. Third-party content retains its own terms; see the [material notes](showcase/#material-and-licensing-notes--素材与许可).

### All fields and examples

| Field | Example and material | Evidence |
| --- | --- | --- |
| Surveying | Point-cloud registration: [comparison package](showcase/surveying/comparison-package.zip) | Partial reproduction |
| Mechanical engineering | Bearing-fault diagnosis: [report](showcase/mechanical/report.pdf) | Partial reproduction |
| Integrated circuits | Circuit redraw and conditional simulation: [report](showcase/integrated-circuits/report.pdf) | Partial reproduction |
| Communications | UAV communication trajectories: [report](showcase/communications/report.pdf) | Illustrative demo |
| Control engineering | Reference-guided figure reconstruction: [package](showcase/control/reference-guided-package.zip) | Illustrative demo |
| Biomedical engineering | Glycoproteomics calculations: [report](showcase/biomedical-engineering/report.pdf) | Partial reproduction |
| Computer science | Time-series forecasting: [report](showcase/computer-science/report.pdf) | Partial reproduction |
| Electrical engineering | Microgrid harmonic-power simulation: [report](showcase/electrical-engineering/report.pdf) | Illustrative demo |
| Electronics | Neuromorphic circuits: [report](showcase/electronics/report.pdf) | Partial reproduction |
| Finance | Experimental asset markets: [report](showcase/finance/report.pdf) | Partial reproduction |
| Clinical research | Published-data mortality analysis: [report](showcase/clinical-medicine/report.pdf) | Partial reproduction |
| Remote sensing and environment | Urban cooling: [report](showcase/remote-sensing/report.pdf) | Partial reproduction |
| Fluid mechanics | Drop rebound: [report](showcase/fluid-mechanics/report.pdf) | Partial reproduction |
| Aerospace | Compressible flow, shock and acoustics: [report](showcase/aerospace/report.pdf) | Recorded workflow |
| Chemistry | Enzymatic competition: [report](showcase/chemistry/report.pdf) | Illustrative demo |
| Editable diagrams | Native Visio: [example file](showcase/visio/editable-diagrams.vsdx) | Illustrative demo |

Examples include redraws, partial reproductions and conditional simulations; see each source for its methods and limits. Reports are mainly in Chinese.


## Videos and contact

- [Watch project videos on Bilibili](https://space.bilibili.com/3707045870045338/upload/video) (Chinese).
- Email: [2180785192@qq.com](mailto:2180785192@qq.com) · [xiuneng0@gmail.com](mailto:xiuneng0@gmail.com)

## License and attribution

The project skill and original documentation are [MIT licensed](LICENSE). The maintainer has confirmed authorization to redistribute the supplied demonstrations. Reports and posters may include third-party figures, data or software with their own attribution and reuse terms; MIT does not change those rights. See the [showcase material and licensing notes](showcase/#material-and-licensing-notes--素材与许可) and the sources in each report.
