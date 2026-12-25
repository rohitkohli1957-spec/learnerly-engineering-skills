# Business Rules (`rules.md`) Format

One OKF concept file: the domain's business rules and their exceptions, as Example-Mapping cards.

```md
---
type: BusinessRules
title: Business Rules — {Topic}
description: Domain rules for {topic}, each with a concrete example and an exception hunt.
tags: [business-rules, example-mapping, {topic}]
timestamp: {ISO-8601}
---

# Business Rules — {Topic}

## Rule: {one-line statement of the rule}
- **Example:** {a concrete instance where the rule holds}
- **Exception:** {a concrete instance where it does NOT hold — or "none found after probing"}
```

Rules:

- **No rule without at least one concrete example.** An abstraction with no instance is not captured.
- **No rule without an exception hunt.** Record the exception, or explicitly write "none found after probing" — silence is not the same as no exception.
