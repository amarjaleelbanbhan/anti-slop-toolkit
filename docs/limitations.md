# Limitations

- **Slop is contextual and partly subjective.** Labels depend on task, audience, genre, and community. The
  project records disagreement instead of hiding it, and every judgement can be contested.
- **False positives are the main risk.** Style features (em dashes, particular words, polish, lists, design
  trends) are common in human work. Detectors misclassify non-native English writing (S16). The skill and the
  knowledge base forbid treating these features as findings, but any future model could still learn them as
  shortcuts. This is why the evaluation plan measures false-positive rates by language and origin.
- **Language bias.** Everything here is English. Other languages and dialects are unsupported, not "handled".
- **Domain limits.** Code, UI/UX, and media have guidance and patterns but no detection support. The Toolkit has no
  datasets at all; those belong to the separate data collection project.
- **No detection engine or model exists in the Toolkit.** `docs/DETECTION-ENGINE.md` is a design plus an output
  contract. Training data and any training notebook live in the separate data collection project, whose pilot dataset
  was a 42-record synthetic set that cannot support training.
- **The skill's effect is not established.** It passes format validation. Two rounds of agent-arm smoke tests
  (9 cases, one model, the maintainer's global instructions loaded in every arm) found it tied a one-line honesty
  instruction on 8 of 9 cases. It helped on one case, not over-editing good text. The official `claude plugin eval`
  runner (2026-12-01, 16 cases, clean baseline, one run per arm) found no improvement over no plugin, and the skill
  loaded in only 5 of 15 cases where it should.
- **The plugin commands have not been run in a live Claude Code session.** Their command lines are tested; loading and
  invoking them from Claude Code is not.
- **Deterministic checks are narrow.** The citation checker shows that an identifier exists, not that the source
  supports the claim. The evidence checker shows that a verification record is consistent, not that its wording is
  true.
- **Research coverage is partial.** Several sources are unverified at the publisher (see `RESEARCH.md`), and
  many incident and prevalence figures are untested leads.
- **Not a certification.** Nothing here establishes that work is secure, legally compliant, medically safe, or
  free of AI involvement.
