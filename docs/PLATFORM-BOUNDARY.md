# Boundary with the data collection project

Two products came from one codebase. They are now separate.

| | Anti-Slop Toolkit (this repository) | Data collection platform (separate repository) |
|---|---|---|
| Owns | Agent Skill, plugin and commands, checkers, pattern knowledge base, taxonomy, detection output contract, skill evals | Community Lab website, dataset and its schema, annotation tools, training notebook, release tooling |
| Runs without the other | Yes. It imports and calls nothing from the platform | Not yet decided; it is its own project |
| Direction of dependency | None | May read the Toolkit's two published files below |

## The interface

The platform may consume exactly two things from the Toolkit. Both are plain files, not APIs.

1. **`knowledge-base/taxonomy.json`**, the controlled vocabulary of issue tags, domains and severity scale. A platform
   copy should be pinned to a `taxonomy_version` and checked by a sync test on the platform side.
2. **The detector output contract** in [DETECTION-ENGINE.md](DETECTION-ENGINE.md), enforced by
   `tools/model/validate_prediction.py`. A model trained on platform data can plug in behind this contract; the Toolkit
   works without one.

Nothing flows the other way. The Toolkit never reads platform data, and it does not need a database, a network service
or credentials of the platform.

## How the boundary is kept

`tests/test_boundary.py` fails if any Python file under `tools/` or `tests/` mentions a platform path (`community-lab`,
`tools/dataset`, `data/processed`, and similar). It checks code, not prose: documents may say the platform exists.

## What is deliberately not built

No shared package, no API, no schema registry. If the platform later needs more than the two files above, add it
here as a small documented file first, then consume it there.
