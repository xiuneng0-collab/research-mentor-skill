# Research Mentor

A research assistant skill for study planning, evidence review, manuscript revision, and reproducible scientific figures.

[中文说明](README.zh-CN.md)

> Preview release: compatibility and case-study evidence are under review.

## See the research workflow in action

Research Mentor supports an AI-assisted workflow from **research questions and evidence review → study design → modeling and computation → verification → figures and manuscript revision**. Advanced simulations use external solvers and visualization tools; the skill itself is not a solver. Researchers remain responsible for checking results.

### Simulation demonstrations

The animations below come from project-supplied AeroShock videos. They show two views of a compressible-flow simulation, rather than independent benchmarks of the skill.

| Mach 5.93: pressure, density and temperature | Wake: pressure, temperature and velocity |
| --- | --- |
| ![Animated pressure, density and temperature fields around a body](showcase/media/aeroshock-fields.gif) | ![Animated wake visualization showing pressure and velocity](showcase/media/aeroshock-wake.gif) |
| [Watch the original MP4](showcase/media/aeroshock-fields.mp4) | [Watch the original MP4](showcase/media/aeroshock-wake.mp4) |

The source video identifies OpenFOAM and ParaView. These are numerical visualizations; a successful run or visual agreement does not establish experimental validation or mesh convergence. The project reports indicate that some convergence and independent validation work remains, and the quantitative NASA comparison requires review. See the [aerospace report](showcase/aerospace/report.pdf) for scope and limitations.

### More examples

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
<tr><td width="50%"><a href="showcase/media/neuroscience-poster.png"><img src="showcase/media/neuroscience-poster.png" width="400" alt="Neuroscience case-study cover"></a></td><td width="50%"><a href="showcase/media/cognitive-science-poster.png"><img src="showcase/media/cognitive-science-poster.png" width="400" alt="Cognitive science case-study cover"></a></td></tr>
<tr><td>Project-supplied source-data redraw and exploratory partial cohort reanalysis; see the poster for scope.</td><td>Project-supplied behavioral and EEG/ERP paper examples; see the poster for scope.</td></tr>
</table>

These covers are project-supplied presentation materials, not independent benchmarks; the underlying case reports and code for these two posters are not included in this repository. Third-party content retains its own terms; see the [material notes](showcase/#material-and-licensing-notes--素材与许可).

### All fields and examples

| Field | Example and material |
| --- | --- |
| Surveying | Point-cloud registration: [comparison package](showcase/surveying/comparison-package.zip) |
| Mechanical engineering | Bearing-fault diagnosis: [report](showcase/mechanical/report.pdf) |
| Integrated circuits | Circuit redraw and conditional simulation: [report](showcase/integrated-circuits/report.pdf) |
| Communications | UAV communication trajectories: [report](showcase/communications/report.pdf) |
| Control engineering | Reference-guided figure reconstruction: [package](showcase/control/reference-guided-package.zip) |
| Biomedical engineering | Glycoproteomics calculations: [report](showcase/biomedical-engineering/report.pdf) |
| Computer science | Time-series forecasting: [report](showcase/computer-science/report.pdf) |
| Electrical engineering | Microgrid harmonic-power simulation: [report](showcase/electrical-engineering/report.pdf) |
| Electronics | Neuromorphic circuits: [report](showcase/electronics/report.pdf) |
| Finance | Experimental asset markets: [report](showcase/finance/report.pdf) |
| Clinical research | Published-data mortality analysis: [report](showcase/clinical-medicine/report.pdf) |
| Remote sensing and environment | Urban cooling: [report](showcase/remote-sensing/report.pdf) |
| Fluid mechanics | Drop rebound: [report](showcase/fluid-mechanics/report.pdf) |
| Aerospace | Compressible flow, shock and acoustics: [report](showcase/aerospace/report.pdf) |
| Chemistry | Enzymatic competition: [report](showcase/chemistry/report.pdf) |
| Editable diagrams | Native Visio: [example file](showcase/visio/editable-diagrams.vsdx) |

Examples include redraws, partial reproductions and conditional simulations; see each source for its methods and limits. Reports are mainly in Chinese.

### Videos and contact

- [Watch project videos on Bilibili](https://space.bilibili.com/3707045870045338/upload/video) (Chinese).
- Email: [2180785192@qq.com](mailto:2180785192@qq.com) · [xiuneng0@gmail.com](mailto:xiuneng0@gmail.com)

## What it helps with

- **Research design:** clarify questions, assumptions, evidence requirements, and feasibility risks.
- **Manuscript review:** trace claims to evidence, flag gaps, and organize revisions and reviewer responses.
- **Reproducible figures:** plan an auditable package with scripts, inputs, assumptions, and outputs.

The core instructions and most references are currently in Chinese. English-language performance has not been systematically evaluated.

## Install and try

1. Review the [skill instructions](research-mentor/SKILL.md) and accompanying scripts. Download this repository or the [preview ZIP](research-mentor-skill-preview.zip).
2. Copy the complete `research-mentor` directory into the skills directory for your client. Documented project-level locations are `.agents/skills/` for Codex and `.claude/skills/` for Claude Code. Start a new session after installation. See the [OpenAI installation reference](https://developers.openai.com/api/reference/cli) and [Claude Code skills documentation](https://code.claude.com/docs/en/skills) for client-specific instructions.
3. Ask for the skill by name or describe a suitable task. Keep `SKILL.md`, `references/`, and `scripts/` together. These installation instructions do not mean every client or workflow has been tested.

### Example prompts

**Plan a study**

> Use Research Mentor to review this study plan: [paste question, methods and constraints]. Identify the claim, assumptions, feasible comparisons, missing evidence, and three next validation steps. Separate what is known from what requires checking.

**Respond to reviewers**

> Use Research Mentor to draft a point-by-point response to these reviewer comments: [paste comments and relevant manuscript excerpts]. For each point, identify the proposed response, manuscript change, and any evidence the authors still need to provide. Do not invent analyses or citations.

**Prepare a reproducible figure**

> Use Research Mentor to plan a figure package for these data: [describe data and desired figure]. Include a data dictionary, plotting script, assumptions and checks. If example data are needed, label them synthetic.

These are starter prompts, not benchmark results. Outputs depend on the model, supplied material, available tools, and researcher review.

## Dependencies and scope

The core skill is text plus references; optional scripts and advanced workflows may require Python, plotting packages, or other software. Check the script and its documentation before running. The geology-specific module refers to a separate skill not included here. Figure scaffold commands are relative to the skill directory. The core instructions and most references are currently in Chinese; English-language performance has not been systematically evaluated.

## Research integrity

Researchers must verify sources, calculations, permissions and conclusions. Label synthetic data clearly. Generated figures and successful runs alone do not establish scientific validation.

## Case studies

Explore [cross-disciplinary demonstrations](showcase/) spanning research, simulation and editable diagrams. The linked reports describe their own methods and limitations; they are project-supplied materials, not independently audited benchmarks. Many comparisons are partial or conditional.

## License

Project skill and original documentation are MIT licensed. See [LICENSE](LICENSE). Demonstration materials can include third-party figures, data, or software with their own terms; see the [showcase licensing notes](showcase/#material-and-licensing-notes--素材与许可).
