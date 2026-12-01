# Equipping: purpose and plugin-wide principles

**Purpose**: The actor (a person or an agent) holds correct knowledge at the moment of action, at the lowest total cost.

```
total cost = create + maintain + (cost per use × uses) + cost of errors
```

Scope: knowledge for deciding and acting (how-to and reference in Diátaxis terms). Knowledge for learning and understanding (tutorials, explanation) is judged by other measures and is out of scope.

`placing` decides where each piece of knowledge lives; `distilling` writes what goes into a document. Both follow the two principles below.

| Principle | Rule | Evidence |
|---|---|---|
| Faithful to the source | Add nothing the source, the user's decisions, or the user's own edits do not establish, and drop nothing they do. A record, role, or process that seems needed is a question for the user, not text in the output | Failures: a record destination and a judge were added; an inline comment anchor was lost on rewrite |
| Verdict independent of the writer | The writer does not decide pass or fail. A script, or an agent that did not write the output, does | Enforced by `skills/distilling/scripts/check_doc.py` |

A rule enters a skill only with evidence: an observed failure, enforcement by a check, or research. A concrete rule (notation, marker lists, conventions) lives in a reference or a check, derived from one principle; skill bodies hold principles only.
