# Security and privacy

## Reporting

Please do not open a public issue for:

- a secret, credential, or personal data found in the repository;
- a vulnerability in the tools (for example unsafe file handling in a script).

Instead, use GitHub's private vulnerability reporting on this repository (Security tab, "Report a vulnerability"). If
that is unavailable, open an issue saying only that you need a private contact, without details. We aim to acknowledge
within 7 days. This is a volunteer project, so no response time is guaranteed.

## Scope notes

- `tools/checks/evidence.py`, `tools/kb/kb.py`, `tools/skill/validate_skill.py`, `tools/model/validate_prediction.py`
  and `tools/taxonomy/render_taxonomy.py` read local files and make no network calls.
- `tools/checks/citations.py` is the one exception. It sends the DOIs, arXiv IDs and URLs it finds in the file you give
  it to doi.org, Crossref, arXiv and the URLs themselves. Do not run it on text that contains identifiers you must not
  disclose. `--no-network` disables all requests.
- The Agent Skill is guidance text and ships no scripts. Audit any skill before installing it, including this one: a
  skill can direct an agent to use tools. The two plugin commands in `commands/` run only the checkers above.
- Nothing in this project certifies that any software is secure.
