# Install and run Research Mentor

[English home](README.en.md) · [中文首页](README.md) · [Preview ZIP](research-mentor-skill-preview.zip)

The public preview provides study design, evidence review, manuscript support and scientific figure workflows. An [English workflow guide](research-mentor/references/engineering-workflow.en.md) covers the first three tasks. Most detailed references are in Chinese.

## Run the example first

Download and extract the preview ZIP. From the directory containing `research-mentor/`, run:

```sh
python research-mentor/examples/onera-m6/verify.py
```

Use `python3` if that is your launcher. Python 3.10+ and access to the NASA Glenn archive are sufficient. The first lines should report 270 of 271 paired measurements and a Cp RMSE of 0.15165. The [example guide](research-mentor/examples/onera-m6/README.md) covers offline input, saving a report and using it in an agent session.

## Install for a project

Copy the extracted `research-mentor/` folder into the skill directory for the project where you work. Keep its scripts, references and example with `SKILL.md`.

| Client | Project directory | Invocation in a new session |
| --- | --- | --- |
| Codex | `.agents/skills/research-mentor/` | Mention `$research-mentor` |
| Claude Code | `.claude/skills/research-mentor/` | Invoke `/research-mentor` |

Verify that `SKILL.md` is directly inside the destination shown above. If you are upgrading, review the existing installation before replacing its folder. Start a new session in your project. See the [OpenAI skill installation reference](https://developers.openai.com/api/reference/cli) and [Claude Code skills reference](https://code.claude.com/docs/en/skills) for host-specific paths and settings.

For example, if you extracted the preview at your project root, use these PowerShell commands to copy it for Codex. Change `.agents` to `.claude` for Claude Code.

```powershell
New-Item -ItemType Directory -Path .agents/skills -Force | Out-Null
Copy-Item -LiteralPath research-mentor -Destination .agents/skills/ -Recurse
```

On macOS or Linux, the equivalent is:

```sh
mkdir -p .agents/skills
cp -R research-mentor .agents/skills/
```

Try the [English example prompt](research-mentor/examples/onera-m6/README.md#try-it-with-research-mentor) in your client. The pressure audit is a Python command and can be run independently of model access. Agent responses depend on the client, model and inputs.

### 中文简要安装

解压后把完整的 `research-mentor/` 复制到项目的 `.agents/skills/`（Codex）或 `.claude/skills/`（Claude Code）。确认文件夹下直接有 `SKILL.md`，另开会话后调用。对照上方命令即可复算 ONERA M6 的压力系数误差。
