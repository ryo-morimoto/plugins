---
name: shaping
description: Design units with a responsibility and a boundary from structured elements - one reason to change per unit, a decidable inside and outside, contracts between units. Use when splitting work, a system, or a document into units, naming them, or handing a unit to someone.
---
## Responsibility
From elements and their relations, design units. A responsibility is one reason to change and the rules it protects. A boundary keeps that reason from leaking out; units deal with each other only through contracts. The design does not depend on the environment.

- Input: elements and their relations.
- Output: units, each with a responsibility, a boundary, a contract, and a name.

## Not this skill
- Finding the elements: structuring.
- Looking at budget, people, time, or tools: fitting.
- Deciding whether the work is worth doing: betting.

## Rules
- Things with different reasons to change go in different units, documents included: a page that points to where things live does not also hold rules.
