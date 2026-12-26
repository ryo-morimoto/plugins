# Lenses

Criteria for judging, dividing and proving. Read a lens only when its subject is yours. Paths written inside a lens are relative to this folder.

| Lens | Read it when the subject is |
|---|---|
| `contracting-modules.md` | where to split code, what each part hides and promises |
| `bounding-contexts.md` | where to split a business domain, one word with two meanings |
| `delegating-decisions.md` | which role or team decides what |
| `partitioning-responsibilities.md` | whether an existing division holds: gaps, overlaps, conditions that cross units |
| `choosing-defaults.md` | a default value, a default behaviour or a new setting |
| `planning-breaking-changes.md` | removing, renaming, deprecating or changing something others rely on |
| `native-vs-custom-ui.md` | a platform's own UI part or a custom one |
| `triaging-contributions.md` | answering a request, proposal or pull request from outside |
| `names.md` | whether to name something, what to call it, whether a name should change |
| `sizing-upfront-design.md` | how much to design, research or plan before acting |
| `issue-reports.md` | whether a bug, feature or security report is true |
| `rust-performance.md` | speed, memory or IO of Rust code |
| `instruction-effects.md` | whether a skill, prompt or instruction changes behaviour |

A repository can add its own in `.agents/lenses/`, listed the same way in `.agents/lenses/README.md`. On a conflict, the repository's lens wins.
