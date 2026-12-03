<p align="center"><img src="docs/assets/logo.svg" alt="Anti-Slop Toolkit logo: a hand-drawn person holding a magnifying glass with a check mark in it" width="160"></p>

# Anti-Slop Toolkit

An Agent Skill, a pattern knowledge base and two deterministic checkers that help people and AI agents produce work
that holds up when someone checks it, uses it, relies on it, and maintains it. It ships as one Claude Code plugin.

**Status: early, pre-release (plugin and skill 0.3.3).** The checkers and validators are tested. The skill is
format-valid, but there is no proof that it improves agent output: in the official eval (16 cases, one run per arm) it
showed no improvement over no plugin and loaded in at most 5 of 15 cases ([evaluation report](docs/EVALUATION-REPORT.md)).
There is no detection engine and no trained model. Read [docs/limitations.md](docs/limitations.md) before relying on
anything here.

## What "slop" means here

An artifact is potential slop when it presents itself as meeting the standard of its purpose (a README, a research
summary, a status report, a lesson) but materially fails that standard when examined in context. Every finding must
state the standard, what failed, why it matters, and the evidence.

- **This is not AI detection.** AI-assisted work can be excellent, and human work can be slop. AI authorship and
  quality are separate variables, and this project models quality.
- **Patterns are prompts, not proof.** An em dash, the word "delve", a gradient, or a bulleted list proves nothing by
  itself. Detectors misclassify non-native English writing (Liang et al. 2023; see [RESEARCH.md](RESEARCH.md)).

## What is in the Toolkit

| Part | Path | State |
|---|---|---|
| Agent Skill (prevention and review) | [`skills/anti-ai-slop/`](skills/anti-ai-slop/SKILL.md) | Format-validated. No measured improvement; loads rarely on its own |
| Plugin command `/anti-ai-slop:check-citations` | [`commands/check-citations.md`](commands/check-citations.md) | Runs the citation checker on a file. Run in a headless Claude Code session after a marketplace install (2026-12-03) |
| Plugin command `/anti-ai-slop:check-evidence` | [`commands/check-evidence.md`](commands/check-evidence.md) | Runs the evidence-record checker on a claims file. Same live test |
| Citation existence checker | [`tools/checks/citations.py`](tools/checks/citations.py) | DOIs, arXiv IDs and URLs against free public services. Existence only. Tested offline |
| Evidence-record checker | [`tools/checks/evidence.py`](tools/checks/evidence.py) | A "verified" claim needs a command, exit code 0 and output found in a saved file. Does not judge wording. Tested |
| Pattern knowledge base | [`knowledge-base/`](knowledge-base/PATTERNS.md) | 50 patterns, 13 false-positive controls, 15 categories ([coverage](knowledge-base/COVERAGE.md)). Schema-validated. Detection: none, except citation-existence checks |
| Taxonomy | [`TAXONOMY.md`](TAXONOMY.md), [`knowledge-base/taxonomy.json`](knowledge-base/taxonomy.json) | 30 controlled tags. The Toolkit owns it |
| Detection output contract | [`docs/DETECTION-ENGINE.md`](docs/DETECTION-ENGINE.md), [`tools/model/validate_prediction.py`](tools/model/validate_prediction.py) | Design plus a contract validator. No engine exists |
| Skill evals | [`evals/`](evals/) | 18 cases (the official run covered 16) and past reports. Static structure tests run offline; real runs use your Claude plan |

There are no sub-agents and no hooks. Nothing in the project's earlier plans defined any, and none were invented.

## Install

Requires Python 3.10 or newer for the tools. The tools use only the standard library; the tests also need `pytest`.

```bash
claude plugin marketplace add amarjaleelbanbhan/anti-slop-toolkit
claude plugin install anti-ai-slop@anti-slop-toolkit
```

Tested (2026-12-03): adding the marketplace from a local clone, installing the plugin, and running both commands and the
skill in a headless Claude Code session. The `amarjaleelbanbhan/anti-slop-toolkit` form pulls the same files from GitHub.
The plugin adds about 200 tokens to every session; the skill body (about 2,000 tokens) loads only when it is used.
To use only the skill, copy `skills/anti-ai-slop/` to `~/.claude/skills/` or `<project>/.claude/skills/`. Details and
other options: [docs/installation.md](docs/installation.md).

## Use

```bash
python tools/checks/citations.py paper.md              # do these DOIs, arXiv IDs and URLs exist?
python tools/checks/evidence.py claims.json            # does each "verified" claim have evidence?
python tools/model/validate_prediction.py in.txt out.json   # does a detector output obey the contract?
```

Inside Claude Code, with the plugin installed, the same checkers run as `/anti-ai-slop:check-citations <file>` and
`/anti-ai-slop:check-evidence <claims.json>`.

The skill loads on its own only some of the time (at most 5 of 15 eval cases). To make sure it is applied, call it by
name: `/anti-ai-slop:anti-ai-slop review this README intro: "..."`. Worked examples with real output: [docs/TUTORIAL.md](docs/TUTORIAL.md).

## Check the Toolkit itself

```bash
python -m pytest -q
python tools/skill/validate_skill.py skills/anti-ai-slop
python tools/kb/kb.py validate
python tools/kb/kb.py render --check
python tools/taxonomy/render_taxonomy.py --check
claude plugin validate .
```

## Extend it

| You want to add | Do this |
|---|---|
| A pattern | Edit `knowledge-base/patterns.json`, add its ID to a category, run `python tools/kb/kb.py render` |
| A taxonomy tag | Edit `knowledge-base/taxonomy.json`, run `python tools/taxonomy/render_taxonomy.py` |
| Guidance for a new domain | Add `skills/anti-ai-slop/references/<domain>.md` and one link in `SKILL.md` |
| A checker | Add `tools/checks/<name>.py` (standard library, offline tests with a fake fetcher), then a command in `commands/` only if it should run from Claude Code |
| An eval case | Add `evals/aas-<case>/` and run `python -m pytest tests/test_eval_cases.py` |

Full rules: [CONTRIBUTING.md](CONTRIBUTING.md).

## Relation to the data collection project

The Toolkit does not need, import or call anything from the data collection platform (dataset, annotation tools,
training notebook, Community Lab website). The boundary and the one small interface between them are written down in
[docs/PLATFORM-BOUNDARY.md](docs/PLATFORM-BOUNDARY.md), and a test fails if Toolkit code points at platform paths.
The knowledge base fields named `dataset_tags` and `dataset_track` keep their original names; they describe taxonomy
tags and coverage status, not files in this repository.

## License

Code, the Agent Skill and eval cases: Apache-2.0 ([LICENSE](LICENSE)). Knowledge base, taxonomy and documentation:
CC BY 4.0 ([LICENSE-DOCS.md](LICENSE-DOCS.md)). See [NOTICE.md](NOTICE.md).
