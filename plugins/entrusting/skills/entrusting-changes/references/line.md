# The line file

`entrust.py` reads `.agents/entrusting.json`. Write texts in the person's language, in words they would use.

| Field | Meaning |
|---|---|
| `title`, `summary`, `status` | heading, the line in one or two sentences, whether the person has agreed |
| `events[].id`, `tier`, `what` | short name, `A` to `D`, the event as the person would say it |
| `events[].guard` | what guards it today |
| `events[].gap`, `fix` | the gap and its smallest fix, no full stop at the end. Empty when there is none |
| `events[].guess` | `true` when the tier is your guess |
| `events[].closed` | `true` only when a check you have seen run makes an `A` event impossible. Its changes then go to another reader instead of the person |
| `events[].paths` | globs of the files where a change could cause it. A change takes the highest tier it touches; one that touches no event is sent to the person, so end with a wide event in C or D |
| `agreed` | the day the person agreed to the line. `record` counts from here, or from the event's last move |
| `gate` | optional. `"push"` when a change takes effect on leaving the machine, as in a public repository. Without it, a change is stopped where it enters the default branch |
| `today` | optional, to compare with. `ask`: globs that already need the person. `gated`: text in the commit message of changes that really passed a gate; leave `today` out if nothing stops a change today |
| `predict[]` | at most three: `ask`, `choices`, `answer` (index from 0), `actual`, `proof` |
| `moves[]` | `{ "date", "event", "from", "to", "why" }`, one for each move the person made |
| `misses[]` | `{ "date", "event", "commit", "note" }`, one for each mistake found after it landed |

## Example

```json
{
  "title": "Shop: what the AI may finish alone",
  "summary": "Changes we would notice and can undo go in without waiting. Mistakes nobody would notice need another reader. What cannot be undone is asked first.",
  "status": "proposal",
  "events": [
    {
      "id": "lost-orders",
      "tier": "A",
      "what": "Orders customers placed are gone",
      "guard": "nightly backup",
      "gap": "restoring has never been tried",
      "fix": "restore last night's backup into a scratch database once",
      "paths": [
        "db/migrations/**",
        "src/orders/store.ts"
      ]
    },
    {
      "id": "wrong-total",
      "tier": "B",
      "what": "A customer is charged the wrong amount and nobody sees it",
      "guard": "tests for totals",
      "gap": "",
      "fix": "",
      "paths": [
        "src/pricing/**"
      ]
    },
    {
      "id": "down",
      "tier": "C",
      "what": "The shop does not open",
      "guard": "uptime alert, one-step rollback",
      "gap": "",
      "fix": "",
      "paths": [
        "src/**"
      ]
    },
    {
      "id": "looks",
      "tier": "D",
      "what": "Colours or wording are off",
      "guard": "none needed",
      "gap": "",
      "fix": "",
      "guess": true,
      "paths": [
        "styles/**",
        "**/*.md"
      ]
    }
  ],
  "predict": [
    {
      "ask": "A coupon makes the total negative. What is charged?",
      "choices": [
        "The negative amount is refunded",
        "Zero",
        "The order is refused"
      ],
      "answer": 1,
      "actual": "Zero. The total never goes below it.",
      "proof": "src/pricing/total.test.ts, run today"
    }
  ],
  "moves": []
}
```
