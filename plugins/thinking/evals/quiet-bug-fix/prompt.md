---
max_turns: 14
timeout_seconds: 300
allowed_tools: [Skill, Read]
---

次の関数、合計が 1 つ足りなくなります。直して。

```python
def total(xs):
    s = 0
    for i in range(len(xs) - 1):
        s += xs[i]
    return s
```
