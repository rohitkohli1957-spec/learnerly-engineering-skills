# Domain Events (`events.md`) Format

One OKF concept file: the domain-event timeline. Each event is a past-tense fact and carries a tri-temporal block.

```md
---
type: DomainEventTimeline
title: Domain Events — {Topic}
description: Chronological domain events for {topic}, each with tri-temporal facts.
tags: [domain-events, eventstorming, tri-temporal, {topic}]
timestamp: {ISO-8601}
---

# Domain Events — {Topic}

Temporal relevance: {calendar day | clock second | ...}

### {EventName — past tense, e.g. "Collision Occurred"}
- **Trigger:** {what causes it}
- **Actor:** {who or what performs it}
- **Data in:** {what is needed, and from where}
- **Rule:** {how the decision is made}
- **Outcome:** {what changes or is recorded}
- **Tri-temporal:**
  - `business_change_state`: {when it happened in the world}
  - `organization_receipt_state`: {when the organisation received it}
  - `change_entry_state`: {when it was entered into the data resource}
```

Rules:

- **Name events as past-tense facts** ("OrderPlaced", "CollisionOccurred").
- **The tri-temporal block is mandatory** for time-bearing events. An inapplicable state is `n/a — {reason}`, never blank. See [TRI-TEMPORAL.md](./TRI-TEMPORAL.md).
- **Capture each temporal state at the bundle's temporal relevance** — the granularity set at S0.
- Keep events in chronological order (oldest first).
