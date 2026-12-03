# Changelog

## [Unreleased]

Versions: the plugin and the skill share one version (0.3.3 now). There is no release yet.

### Changed (2026-12-03): the Toolkit became its own repository
- Split out of the combined `anti-ai-slop` repository. This repository keeps the skill, the plugin, the two checkers,
  the pattern knowledge base, the taxonomy, the detection output contract and the skill evals. The dataset, annotation
  tools, training notebook and Community Lab website stay in the data collection project.
- The Toolkit now owns the taxonomy: `data/schema/taxonomy.json` moved to `knowledge-base/taxonomy.json`, and
  `tools/dataset/render_taxonomy.py` became `tools/taxonomy/render_taxonomy.py`. `TAXONOMY.md` no longer lists dataset
  records as examples, because the dataset is not part of the Toolkit.
- `tests/test_boundary.py` fails if Toolkit code points at data platform paths.

### Added
- `.claude-plugin/marketplace.json`: a single-plugin marketplace, so the plugin installs with `claude plugin marketplace add` and
  `claude plugin install`. Verified from a local clone in a throwaway project; the two commands and the skill were run in
  `claude -p` on 2026-12-03.
- Plugin commands `/anti-ai-slop:check-citations` and `/anti-ai-slop:check-evidence`, which run the two checkers.
  `tests/test_plugin_commands.py` runs the exact line each command contains; both were also run in `claude -p`
  after a marketplace install (2026-12-03).

### Fixed
- `SECURITY.md` said the tools make no network calls. `tools/checks/citations.py` does (doi.org, Crossref, arXiv, and the
  cited URLs); the document now says so.

### History before the split
The earlier history of the skill, knowledge base, checkers and evals (skill 0.2.0 to 0.3.3, knowledge base 31 to 50
patterns, the official eval rounds) is in the commit history and `CHANGELOG.md` of
https://github.com/amarjaleelbanbhan/anti-ai-slop.
