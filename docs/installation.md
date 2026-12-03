# Installing the Agent Skill

The skill is a folder, `skills/anti-ai-slop/`, with a `SKILL.md` and reference files. It has no scripts and no
dependencies. The plugin adds two commands that run the Toolkit's checkers (`commands/`).

## What was tested (2026-11-30, Windows 11)

| Check | Result |
|---|---|
| `python tools/skill/validate_skill.py skills/anti-ai-slop` (rules from Anthropic's docs: name, description, portable frontmatter keys, length, link depth, no scripts) | PASS, 0 warnings |
| `claude plugin validate .` (Claude Code 2.1.270, plugin manifest) | "Validation passed" (re-run 2026-12-01: passed) |
| Loading the skill in a live Claude Code session | Invoked by name in `claude -p` on 2026-12-03 (it ran). Automatic loading is rare; see the evaluation report |
| `claude plugin eval . --case "aas-*"` | **Not run**: the CLI was not logged in (`claude auth status`: `loggedIn: false`, checked again 2026-12-01). A different, agent-arm method was used for smoke tests; see `docs/EVALUATION-REPORT.md` |
| claude.ai upload, Skills API, other agents | **Not tested** |

## Claude Code: personal (all projects)

```bash
git clone https://github.com/amarjaleelbanbhan/anti-slop-toolkit.git
# macOS / Linux
cp -r anti-slop-toolkit/skills/anti-ai-slop ~/.claude/skills/
```

```powershell
Copy-Item -Recurse anti-slop-toolkit\skills\anti-ai-slop $HOME\.claude\skills\
```

## Claude Code: one project
Copy the folder to `<your-project>/.claude/skills/anti-ai-slop/` and commit it.

## Claude Code: as a plugin
This repository is a plugin (`.claude-plugin/plugin.json`) and a single-plugin marketplace
(`.claude-plugin/marketplace.json`):

```bash
claude plugin marketplace add amarjaleelbanbhan/anti-slop-toolkit
claude plugin install anti-ai-slop@anti-slop-toolkit
```

Tested on 2026-12-03 from a local clone (`claude plugin marketplace add <path>`, project scope, then install): the plugin
loaded as version 0.3.3, and `/anti-ai-slop:check-evidence`, `/anti-ai-slop:check-citations` and
`/anti-ai-slop:anti-ai-slop` all ran in `claude -p`. The GitHub form is the same files fetched from the repository. The
commands call `python`, so Python 3.10 or newer must be on the PATH. If you installed an older `anti-ai-slop` plugin from
the earlier combined repository, run `claude plugin uninstall anti-ai-slop@anti-ai-slop` first.

## claude.ai (unverified)
Anthropic's docs say custom skills are uploaded as a zip in settings on paid plans with code execution enabled.
Zip the `anti-ai-slop` folder itself. The frontmatter uses only the keys documented as accepted outside Claude
Code (`name`, `description`, `license`, `metadata`).

## Other agents
The skill is plain Markdown with standard Agent Skills frontmatter. Agents that support the Agent Skills format
may load it, but **this has not been tested with any agent other than Claude Code's validator**, and no
compatibility is claimed. For an agent without skill support, you can paste `SKILL.md` into its instructions and
lose progressive disclosure.

## Running the skill's evals
Evals start real Claude sessions and use your plan or API credits. Record results in `docs/EVALUATION-REPORT.md`.

```bash
claude auth login            # once, in your own terminal
claude plugin eval . --case "aas-*" --runs 1 --trust-plugin --max-cost-usd 4 --json evals/reports/<date>-runs1.json
```
