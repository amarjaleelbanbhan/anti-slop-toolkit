## What and why

## Checks run (paste the summary lines)
- [ ] `python -m pytest -q`
- [ ] `python tools/skill/validate_skill.py skills/anti-ai-slop` (if the skill changed)
- [ ] `python tools/kb/kb.py validate` and `render --check` (if the knowledge base changed)
- [ ] `python tools/taxonomy/render_taxonomy.py --check` (if the taxonomy changed)
- [ ] `claude plugin validate .` (if the manifest or commands changed)
- [ ] Skill evals run, with the result pasted (if the skill's behaviour changed), or "not run" stated

## Honesty checklist
- [ ] No fabricated sources, data, metrics, or test results.
- [ ] Synthetic examples are marked as synthetic.
- [ ] Untested parts are stated as untested.
