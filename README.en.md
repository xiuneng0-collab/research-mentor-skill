# Research Mentor

**Research Mentor — AI Research & Engineering Copilot**

*From research questions to verified results.*

An AI research system for scientific and engineering innovation, spanning theory, experimentation, validation, and scholarly communication.

> Help newcomers learn professional research methods and experienced researchers reach new levels of productivity.

This repository is a **Public Preview** with an installable agent skill, selected workflows, scripts, and cases. Start with study design, evidence checks, manuscript revision, or reproducible figures. Simulations and experiments depend on access to the relevant tools, environments, and research inputs. Most detailed references are in Chinese. An English guide and a runnable example are available. An evaluation of English-language agent responses is planned.

[Quick Start](#quick-start) · [Try the ONERA M6 Example](research-mentor/examples/onera-m6/) · [Who it is for](#who-it-is-for) · [Core capabilities](#core-capabilities) · [Featured Case](#featured-case-aeroshock) · [Example Outputs](#example-outputs) · [Public Preview](#public-preview-and-full-workflow) · [Explore a Case](#explore-the-showcase) · [Project Website](https://xiuneng0-collab.github.io/research-mentor-skill/) · [Bilibili Videos](https://space.bilibili.com/3707045870045338/upload/video) · [中文说明](README.md)

![Research Mentor / 科研导师 — research workflow cover](showcase/media/research-mentor-cover-v3.png)

## Contents

- [Quick Start and installation](#quick-start) · [Who it is for](#who-it-is-for) · [Core capabilities](#core-capabilities) · [Evaluation roadmap](#evaluation-roadmap)
- [Bilibili videos](#video-demonstrations-on-bilibili) · [Douyin account](#douyin-account)
- [Molecular dynamics demos](#molecular-dynamics-six-simulation-demos)
- [Featured case: AeroShock](#featured-case-aeroshock) · [Example outputs](#example-outputs)
- [Public Preview and full workflow](#public-preview-and-full-workflow)
- [Disciplines and software](#disciplines-and-software)
- [Bioinformatics figure gallery](#bioinformatics-figure-gallery) · [Explore the showcase](#explore-the-showcase) · [All fields and examples](#all-fields-and-examples)
- [Videos and contact](#videos-and-contact) · [License and attribution](#license-and-attribution) · [中文说明](README.md)

## Quick Start

**Try the ONERA M6 pressure audit.** Download and extract the [Public Preview ZIP](research-mentor-skill-preview.zip). From the directory containing `research-mentor/`, run with Python 3.10+:

```sh
python research-mentor/examples/onera-m6/verify.py --output report.json
```

This checks saved SU2 predictions against the published wind-tunnel table. Expect **270 of 271 paired measurements**, an overall **Cp RMSE of 0.15165**, and higher error near the wingtip. The run uses Python's standard library and fetches the measurement file from the NASA Glenn archive. [Example guide and expected results](research-mentor/examples/onera-m6/)

**Use Research Mentor in your client.** Install the skill for [Codex or Claude Code](INSTALL.md), start a new session and provide the generated report:

> Use Research Mentor to review my ONERA M6 pressure audit in `report.json`. Explain the overall error, the largest sectional discrepancy and the excluded point. Draft a Results sentence grounded in the evidence and suggest two follow-up checks.

For a study design review, share your research question, proposed methods, available evidence and constraints, then ask for a design diagnosis, evidence gaps and three next checks. [English workflow guide](research-mentor/references/engineering-workflow.en.md)

## Who it is for

### Research training and career development

| Audience | Where to start |
| --- | --- |
| Undergraduates and new researchers | Learn to read papers and check evidence, run a first reproduction, and plan a research project or capstone. |
| Research master's students | Compare topics, find relevant baselines, reproduce results or figures, and organize experiments, a thesis, and a defense. |
| Professional and part-time graduate students | Turn a workplace problem into measurable criteria and plan validation within data, time, and equipment constraints. |
| PhD students | Develop testable contributions, strengthen theory, build baselines and ablations, and connect a series of results. |
| Postdocs and early-career researchers | Compare research directions and costs, build a verification plan, and prepare papers, proposals, and collaborative deliverables. |
| Researchers entering a new field and independent learners | Learn the terminology, methods, and tools through a representative paper or reproducible task. |

### Universities, research institutes, and industry

| Audience | Where to start |
| --- | --- |
| Faculty and research mentors | Explore research directions, shape the scientific question and approach for grants, and review student designs and manuscripts. |
| Research institute staff | Break down interdisciplinary questions, connect models with experiments, and compare results across tools and reference datasets. |
| Experimental researchers and lab specialists | Plan controls, repeats, and data records, then trace processing from raw observations to figures. |
| Algorithm, ML, and data science researchers | Compare public baselines, check splits and training configurations, and design ablations, robustness tests, and error analysis. |
| Simulation, controls, structural, and energy engineers | Document operating conditions and solver inputs, then check convergence, mesh sensitivity, and benchmark agreement. |
| Electrical, electronics, embedded, and hardware engineers | Define models and test requirements for circuits, controllers, RTL, or interfaces, and organize waveforms, build records, and acceptance evidence. |
| Clinical, biomedical, and public health researchers | Clarify questions, data sources, independent units, statistical analyses, and the scope of the evidence. |
| Business, finance, social science, and applied researchers | Compare sampling, measurement, and modeling choices, and document robustness checks and reproducible analyses. |

### Research teams, reviewers, and delivery

| Audience | Where to start |
| --- | --- |
| Labs and interdisciplinary collaborators | Align inputs, output definitions, and reproduction targets so code, raw results, figures, and papers can be traced together. |
| Principal investigators, R&D managers, and technical leads | Define technical milestones, document risks and deliverables, and coordinate review and handover. |
| Manuscript reviewers and independent verification teams | Check claims against evidence, recompute key values, and identify comparability gaps and follow-up tests. |
| Technology transfer and delivery teams | Document reusable configurations, verification coverage, and limitations so the next team can rerun and interpret the work. |

## Core capabilities

Start with the task you need to solve. These capabilities describe the broader workflow. The public preview ships selected tasks and examples. [Available workflows and validation scope](#public-preview-and-full-workflow)

### Research insight

- **Question selection and feasibility**. Turn a broad idea into a testable question, define the evidence it needs, and choose the first tractable task within the available time, data, and compute.
- **Literature and evidence review**. Compare related methods, baselines, datasets, and limitations in a source-linked literature table.
- **Research direction**. Weigh a new project, a reproduction, a time-boxed trial, or a narrower scope, then identify the next check that could change the decision.

### Innovation and problem solving

- **Falsifiable proposals**. State the contribution, its closest precedent, the expected improvement, and what evidence would overturn it.
- **Informative comparisons**. Plan baselines, ablations, robustness checks, and sensitivity analyses that distinguish explanations involving parameters, training budgets, or experimental conditions.
- **Evidence-led iteration**. Use counterexamples, negative results, and failed operating conditions to revise hypotheses, gather evidence, or narrow claims.

### Theoretical reasoning

- **Mathematical modeling**. Define variables, constraints, units, indices, and assumptions so an engineering or scientific model can be checked.
- **Proof review and counterexamples**. Examine assumptions, quantifiers, boundary cases, and intermediate steps, then identify remaining obligations and useful test cases.
- **Theory-to-code alignment**. Check that equations, pseudocode, effective configuration, and output metrics describe the same model and assumptions.

### Engineering practice

- **Reproduction projects**. Identify target figures and metrics, inventory code, dependencies, data, and parameters, and retain run commands, logs, and outputs.
- **Simulation and experimental design**. Document operating conditions, geometry, meshes, materials, boundary conditions, and solvers. Check runtime, convergence, and validation targets. Execution depends on access to the required equipment, software, and licenses.
- **Discipline-specific work**. Select comparison protocols and tools for tasks in fluid mechanics, controls, electronics, materials, remote sensing, finance, and biomedicine. [Disciplines and software](#disciplines-and-software) · [Existing cases](#all-fields-and-examples)

### Scholarly communication

- **Papers and long-form documents**. Organize papers, theses, grant proposals, project reports, technical documentation, and defenses around traceable contributions and limitations.
- **Scientific figures and editable outputs**. Prepare statistical plots, field visualizations, trajectories, and multipanel figures with real inputs, scripts, units, and sources.
- **Review, submission, and revision**. Check claims against figures, review applicable venue rules, and answer actual reviewer comments with links to evidence and revision locations. [Example outputs](#example-outputs)

### Independent verification

- **Recompute key values**. Check samples, denominators, units, splits, and metrics, and test whether aggregate errors conceal large discrepancies in a subgroup or spatial region.
- **Record the level of evidence**. Specify which outputs were redrawn or rerun, which results came from an independent implementation or benchmark, and which assumptions or conditions remain open.
- **Prepare evidence for sign-off**. Link claims to sources, inputs, configurations, logs, and outputs, with discrepancies, failed runs, and unmatched observations documented. [Run the pointwise ONERA M6 audit](research-mentor/examples/onera-m6/)

### Reusable research knowledge

- **Reusable materials**. Capture tested procedures, configurations, scripts, figure templates, and failure modes in reusable cases.
- **Versioned handover**. Record how data, code, results, and manuscripts correspond so collaborators can find decisions and rerun the work.
- **Task-specific guidance**. Use the skill instructions to find the workflow for research design, scientific software, figures, or manuscript review. [Skill instructions](research-mentor/SKILL.md) · [Case gallery](#explore-the-showcase)

## Featured Case: AeroShock

![Animated Mach 5.93 pressure, density and temperature fields](showcase/media/aeroshock-fields.gif)

- **Research task:** Examine Mach 5.93 flow around a nominal geometry and compare selected flow and pressure observations with the NASA-TM-84489 figure plates.
- **Project workflow:** The project reports a 3D numerical run, readback and figure-plate comparison. The supplied record does not identify which steps were performed by Research Mentor or by a person, so it does not establish a specific skill contribution. OpenFOAM performed the numerical solving; the source video identifies ParaView for field extraction and visualization. The skill itself does not solve the flow.
- **Outputs:** Inspect the [project report](showcase/aerospace/report.pdf), including comparison figures, numerical checks and status tables, and the [original field video](showcase/media/aeroshock-fields.mp4). The report mentions archived run files and logs, but those files are not separately included here.
- **Validation status:** The report describes three mesh levels and a half-CFL continuation and a conditional comparison with digitized NASA plates. Reference pressure, measurement identity and point-level experimental data remain unresolved; quantitative NASA validation is **REVIEW_REQUIRED**, and asymptotic convergence and independent experiment remain to be established.

The report distinguishes the Mach 5.93 case from the separate Mach 4 return-capsule case. A simulation or visual resemblance alone does not establish physical validation. See the [wake recording](showcase/media/aeroshock-wake.mp4) and [animated preview](showcase/media/aeroshock-wake.gif) in the showcase.

## Thermal physics: rarefied-gas heat-transfer reproduction

![Steady PINN temperature profile, training loss and analytical comparison](showcase/thermal-physics/steady-pinn.png)

This project-supplied case uses code published by Rhie and colleagues for a partial reproduction and checks of rarefied-gas heat transfer. [Paper DOI](https://doi.org/10.1016/j.applthermaleng.2025.127104) · [Author code](https://github.com/SHRhie/Rarefied_heat_transfer_PINN)

The cylinder surface maps a one-dimensional temperature profile; the training-loss trajectory differs from the paper. The reported 16/17 is the count of figures with at least a partial local figure or panel, not a numerical reproduction rate for the paper. Original pointwise outputs, some conditions and independent validation remain to be checked.

## Molecular dynamics: six simulation demos

Project-supplied animations are rendered from locally computed trajectories; GIFs and videos are transcoded previews.

| Copper indentation · 81,920 atoms | Gas–liquid separation · 1,048,576 particles |
| --- | --- |
| ![Copper indentation](showcase/molecular-dynamics/01_Cu.gif) | ![Gas-liquid separation](showcase/molecular-dynamics/02_LJ.gif) |
| [Video](showcase/molecular-dynamics/01_Cu.mp4) | [Video](showcase/molecular-dynamics/02_LJ.mp4) |

| Liquid water · 172,992 atoms | Graphene fracture · 27,636 atoms |
| --- | --- |
| ![Liquid water](showcase/molecular-dynamics/03_Water.gif) | ![Graphene fracture](showcase/molecular-dynamics/04_Graphene.gif) |
| [Video](showcase/molecular-dynamics/03_Water.mp4) | [Video](showcase/molecular-dynamics/04_Graphene.mp4) |

| Gold nanoparticle heating · 92,055 atoms | Droplet collision · 1,423,906 particles |
| --- | --- |
| ![Gold nanoparticle heating](showcase/molecular-dynamics/05_Au.gif) | ![Droplet collision](showcase/molecular-dynamics/06_Drops.gif) |
| [Video](showcase/molecular-dynamics/05_Au.mp4) | [Video](showcase/molecular-dynamics/06_Drops.mp4) |

Some simulations are literature-guided conditional models, not full figure-by-figure reproductions. Each production condition uses one trajectory; independent-trajectory confidence intervals are not available. Colors and lighting are visualization choices. Raw trajectories and complete projects are not included here.

## Bioinformatics figure gallery

Explore [30 project-supplied figures](showcase/bioinformatics/) covering bulk RNA, single-cell and spatial transcriptomics, cell communication, virtual perturbation, and Mendelian randomization. The [Chinese homepage](README.md#生信图件与论文复现) displays the figures directly. These include redraws, conditional recalculations and exploratory analyses—not independently validated full reproductions or Nature-endorsed figures. The remaining NHANES and SEQUOIA figures await permission review for public display.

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

## Evaluation roadmap

Planned evaluations will cover research newcomers, experienced researchers, faculty, and engineers. Tasks will reflect what each group needs to do, from reaching a first verifiable result to reviewing theoretical claims, assessing a study plan, or reproducing and checking an engineering result. Comparisons will match tasks, models, tools, and budgets where possible and report five dimensions.

| Dimension | What to measure |
| --- | --- |
| **Barrier to entry** | Whether users can prepare inputs, run a workflow, and interpret a first verifiable result independently. |
| **Research depth** | Whether the workflow identifies consequential assumptions and produces sound reasoning, methodological judgments, and counterexamples. |
| **Innovation** | Whether users can formulate falsifiable proposals and design comparisons that distinguish competing explanations. |
| **Engineering reliability** | Whether results can be rerun, traced to evidence, and assessed with documented failures and numerical discrepancies. |
| **Time cost** | Elapsed time, human review, and tool resources needed to meet the same acceptance criteria. |

## Explore the Showcase

**Evidence labels:** *Recorded workflow* links to an existing recording or report of a workflow; *Partial reproduction* means a comparison or rerun with stated limits; *Illustrative demo* is a project-supplied example, diagram or conditional model. None implies independent verification. The [ONERA M6 pressure audit](research-mentor/examples/onera-m6/) is a *Runnable example* for recomputing statistics from saved predictions and published measurements.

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


## Disciplines and software

Research Mentor provides workflow instructions; it **does not bundle these applications or act as a standalone solver**. It can help organize models and data, prepare or review scripts, plan simulations, interpret outputs and document checks. Execution depends on the client having the necessary software, command-line access, interfaces or desktop environment, as well as compatible versions, licenses and hardware. A tool mentioned in a case is not a claim of universal compatibility or automatic control.

| Discipline and task | Software to consider and its role | Case evidence and scope |
| --- | --- | --- |
| Aerospace and compressible flow | **OpenFOAM** for flow solving; **ParaView** for field visualization; **Python** for analysis; **ExactPack** for analytical benchmarks. | The [aerospace report](showcase/aerospace/report.pdf) records an OpenFOAM v2512 run and ParaView post-processing; quantitative NASA comparison remains under review. The reported ANSYS license check failed, so it is not evidence of a completed ANSYS simulation. |
| Fluid mechanics and droplets | **Basilisk** for fluid simulation; **MATLAB / Python** for model calculations, comparison and plotting. | See the [droplet report](showcase/fluid-mechanics/report.pdf) for model comparisons and scope. Running a case requires its own environment and inputs. |
| Mechanical and computational mechanics | **Python** for vibration data, machine learning and plots; appropriate solvers and post-processors as needed. | The [bearing diagnosis report](showcase/mechanical/report.pdf) is a partial reproduction with split and completion limitations; it does not establish a mechanical dynamics model. |
| Control engineering | **MATLAB / Simulink** for control and dynamic-system modeling; **Python** for numerical work; **Visio** for block diagrams. | The [control package](showcase/control/reference-guided-package.zip) contains reference-guided reconstruction and audit artifacts. MATLAB / Simulink are common options here, not a claim that this case used them. |
| Electrical and energy systems | **MATLAB / Simulink** for microgrid and power-electronics models; **Visio** for topology; **Python** for results. | The [electrical engineering report](showcase/electrical-engineering/report.pdf) documents a conditional microgrid simulation; consult it for versions and assumptions. |
| Integrated circuits and EDA | **ngspice** for circuit simulation; **Python** for parameter and result comparisons; **Visio** for topology redraws. | The [integrated-circuits report](showcase/integrated-circuits/report.pdf) documents conditional simulations and figure comparisons; parameters and results differ from the paper. |
| Electronics and neuromorphic computing | **LTspice** for circuits; **Python** for data, waveform comparison and plotting. | The [electronics report](showcase/electronics/report.pdf) describes circuit reruns and conditional models; assumptions remain and independent device testing is pending. |
| Communications and surveying | **Python** for trajectories, data and plots; **Visio** for system diagrams; GIS tools when spatial data require them. | The [communications report](showcase/communications/report.pdf) and [surveying package](showcase/surveying/comparison-package.zip) provide comparisons; Python and GIS are options, not evidence that every interface was tested. |
| Computer science and AI | **Python** for training, analysis and evaluation; choose a deep-learning framework according to the source code and environment. | The [SparseTSF report](showcase/computer-science/report.pdf) documents time-series comparisons; check the actual framework, hardware and environment. |
| Remote sensing and environment | **ArcGIS Pro** for spatial processing and mapping; **Python** for metrics and data analysis. | The [urban cooling report](showcase/remote-sensing/report.pdf) uses author-preprocessed data; it does not rerun the entire raw-imagery acquisition and preprocessing workflow. |
| Biomedical engineering | **Python** for mass-spectrometry data and plots; **DIA-NN** for relevant mass-spectrometry extraction workflows. | The [OxoScan-MS report](showcase/biomedical-engineering/report.pdf) computes from public extracted matrices and exports; mention of DIA-NN does not establish an end-to-end rerun from raw acquisitions. |
| Clinical and public-health research | **R / Python** for statistical analysis, modeling and plots, selected for the data and study protocol. | The [clinical report](showcase/clinical-medicine/report.pdf) is a conditional public-data analysis with data and modeling limits. These are common options, not validated clinical use. |
| Finance and economics | **Stata / Python** for experimental data, statistical checks and figures. | The [finance report](showcase/finance/report.pdf) documents calculations from author-supplied data; see its stated coverage. |
| Chemistry and materials | **Python / R** for public data, numerical modeling and statistical plots; choose laboratory tools for the actual experiment. | The [chemistry report](showcase/chemistry/report.pdf) compares calculations based on public data and code, without repeating the wet-lab experiment. These are general options. |
| Manuscripts and figures | **Word / LaTeX** for manuscripts and layout; **Python** for data figures; **Visio** for editable engineering diagrams. | The [skill instructions](research-mentor/SKILL.md) describe revision, figure and Visio workflows; the [Visio example](showcase/visio/editable-diagrams.vsdx) is a native file. Editing and export require suitable software or interfaces. |

For a specific task, provide the discipline, research objective, operating system, software and version, available license, inputs and expected outputs. Commercial software, GPU workloads and restricted datasets also require appropriate access. Producing a figure or running a script does not by itself validate a scientific conclusion.

## Video demonstrations on Bilibili

[![Bilibili channel screenshot showing three research demonstration video covers](showcase/media/bilibili-video-showcase.png)](https://space.bilibili.com/3707045870045338/upload/video)

Explore videos on research workflows, material-informatics assignments and graduate research. This image is a screenshot of the video listing; click it to open the channel and choose a video. Videos are in Chinese.

## Douyin account

Find **修能** on Douyin by searching the account ID **`zelintongxue`**. The screenshot shows the account and its work; displayed counts and posts may change.

![Douyin account page and featured posts](showcase/media/douyin-profile.png)

## Videos and contact

- [Watch project videos on Bilibili](https://space.bilibili.com/3707045870045338/upload/video) (Chinese).
- Email: [2180785192@qq.com](mailto:2180785192@qq.com) · [xiuneng0@gmail.com](mailto:xiuneng0@gmail.com)

## License and attribution

The project skill and original documentation are [MIT licensed](LICENSE). The maintainer has confirmed authorization to redistribute the supplied demonstrations. Reports and posters may include third-party figures, data or software with their own attribution and reuse terms; MIT does not change those rights. See the [showcase material and licensing notes](showcase/#material-and-licensing-notes--素材与许可) and the sources in each report.
