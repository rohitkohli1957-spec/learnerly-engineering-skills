# Context Map (`context-map.md`) Format

One OKF concept file: the bounded contexts the interview surfaced and how they relate.

```md
---
type: ContextMap
title: Context Map — {Topic}
description: Bounded contexts for {topic} and their relationships.
tags: [bounded-context, context-map, ddd, {topic}]
timestamp: {ISO-8601}
---

# Context Map — {Topic}

## Contexts
- **{Context}** — {one-line purpose}. Vocabulary collision: {a term that means something different here than elsewhere}.

## Relationships
- **{A} → {B}**: {relationship pattern}; {what flows across the boundary}.
```

Rules:

- **A new context is signalled by a vocabulary collision** — the same term meaning different things to different people (surfaced in S4). Record the collision; it is the evidence for the boundary.
- **Name the relationship pattern**: Anti-Corruption Layer, Conformist, Shared Kernel, Customer/Supplier, Partnership, or Open Host Service.
