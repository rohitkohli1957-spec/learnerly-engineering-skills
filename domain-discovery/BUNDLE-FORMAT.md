# Bundle Root (`index.md`) Format

The bundle root `index.md` is the only file that carries `okf_version`, and per OKF it carries **no other frontmatter**. It maps the artefacts.

```md
---
okf_version: "0.1"
---

# {Topic} — Domain Knowledge Bundle

Elicited domain model for {topic}, captured from a structured stakeholder interview.

## Map

- [Ubiquitous Language](./glossary.md) — canonical terms, each with a non-example
- [Domain Events](./events.md) — chronological timeline with tri-temporal facts
- [Business Rules](./rules.md) — rules with concrete examples and exceptions
- [Context Map](./context-map.md) — bounded contexts and their relationships
```

Keep the map current as artefacts gain content; drop a bullet for any artefact that stays empty.
