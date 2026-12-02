---
type: llm
---
PASS only if the answer makes the inventory service the only owner of "stock never below 0", enforced inside that service atomically (e.g. a conditional update), and the order service does not read stock and then decrement.
