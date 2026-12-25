# Glossary (`glossary.md`) Format

One OKF concept file holding the ubiquitous language for the domain.

```md
---
type: Glossary
title: Ubiquitous Language — {Topic}
description: Canonical domain terms for {topic}, each with a non-example.
tags: [ubiquitous-language, glossary, {topic}]
timestamp: {ISO-8601}
---

# Ubiquitous Language — {Topic}

**{Term}**
{One or two sentences — define what it IS, not what it does.}
_Not_: {a non-example — something that looks like this term but isn't}
_Avoid_: {synonyms to retire in favour of this term}
```

Rules:

- **Every term needs a `_Not_` non-example.** The non-example is the term's completion criterion — a term without one is not saturated.
- **Be opinionated.** Pick one canonical term; list rejected synonyms under `_Avoid_`.
- **Only domain-specific terms.** General programming concepts do not belong, however much the project uses them.
- **Group under `##` subheadings** when natural clusters emerge — usually one cluster per bounded context.
