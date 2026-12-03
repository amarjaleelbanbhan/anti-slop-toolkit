# Contributing

This project values verified usefulness over volume: one well-evidenced pattern is worth more than a hundred generated ones.

## Ground rules

- Criticise artifacts and practices, never people or groups. Do not submit material that targets an individual creator.
- Do not submit personal data, private messages, secrets, or copyrighted text without a valid basis.
- Mark synthetic examples as synthetic. Never present them as real community observations.
- Attribute community opinions and give their context (community, platform, date). One comment is not a universal rule.
- Disagreement and counterexamples are welcome. Changes to the taxonomy are recorded in `CHANGELOG.md`.

## Setup and checks

```bash
python -m pip install pytest
python -m pytest -q
python tools/skill/validate_skill.py skills/anti-ai-slop
python tools/kb/kb.py validate
python tools/kb/kb.py render --check
python tools/taxonomy/render_taxonomy.py --check
claude plugin validate .
```

All of these must pass before a pull request is merged. CI runs all but the last (`.github/workflows/ci.yml`).

## What you can contribute

### 0. A new slop category
Check `knowledge-base/COVERAGE.md` first. If nothing fits, open a **New slop category** issue. Label every piece of
evidence as research, primary record, community discussion, or your own proposal. A category is added to
`knowledge-base/categories.json` only with at least one pattern, and its detection status starts at `none`. Listing a
category never means it is supported.

### 1. A pattern
Edit `knowledge-base/patterns.json`, add the pattern's ID to its category in `knowledge-base/categories.json`, then run
`python tools/kb/kb.py render`. Every field is required:

- `id`: the category prefix plus the next number (for example `COD-005`).
- Category and subcategory, name, and description.
- Symptoms, why it matters, and a poor and an improved example (mark both as synthetic unless you have permission to quote).
- Detection, correction, severity, domains, `dataset_tags` (may be empty; these are taxonomy tags), references (source
  IDs, or `PR` for a project recommendation), confidence, and limitations.

A pattern must describe an observable failure relative to a purpose. Style preferences belong in `limitations` as
false-positive risks, not as patterns. Use the **New pattern** issue template to discuss a pattern first.

### 2. A research source
Add a row to `sources/source-register.csv` with what you actually verified, and how. If you could not open the primary
source, say so in `verification`. Preprints, opinion pieces, vendor reports, and community anecdotes must be labelled as such.

### 3. A taxonomy tag
Changing `knowledge-base/taxonomy.json` affects every consumer of the vocabulary, including the data collection
project (see `docs/PLATFORM-BOUNDARY.md`). Open an issue first. A new tag needs a definition, an observable signal, a
counterexample and a verification method, and `TAXONOMY.md` must be regenerated.

### 4. An evaluation case
Use the **Skill evaluation case** issue template, or add a directory under `evals/` named `aas-<case>`. A good case is
one a capable model might fail without the skill, and every case set needs false-positive controls.

### 5. Skill improvements
Keep `SKILL.md` short and put domain detail in `references/`. Add or update an eval case in `evals/` that would fail
without your change. Run `python tools/skill/validate_skill.py skills/anti-ai-slop` and, if you have Claude Code logged
in, `claude plugin eval . --case "aas-*" --runs 1`. Report the result in the pull request. Bump `metadata.version` in
`SKILL.md` and `version` in `.claude-plugin/plugin.json` together; a test keeps them equal.

### 6. A checker or command
Standard library only. Offline tests with a fake fetcher, so the suite stays deterministic. State in the tool's
docstring what it can and cannot verify. Add a command in `commands/` only when it should run from Claude Code, and
test the exact line the command runs (see `tests/test_plugin_commands.py`).

## Human review of contributions
- A maintainer checks every contribution against the source it cites. Unverifiable claims are marked "unverified" or
  removed; they are never silently kept.
- A pattern must describe a failure of purpose, and reviewers will ask for a counterexample.

## Corrections and removal

To correct or remove a pattern or quoted material (for example, if you are the author of text quoted in an example), open
an issue with the **Removal or correction request** template, or follow `SECURITY.md` for anything private.

## Versioning

The plugin and the skill share one version. Every release updates `CHANGELOG.md`. Maintainers tag releases only after CI passes.

## Commits

Use conventional prefixes (`feat`, `fix`, `docs`, `test`, `ci`, `chore`, plus a scope such as `skill` or `kb`). Keep one
logical change per commit. Do not add AI co-author trailers.
