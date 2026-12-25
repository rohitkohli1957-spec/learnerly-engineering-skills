---
name: solution-architect
description: Design an approved feature or capability in detail within Learnerly's approved enterprise architecture.
---
# Solution architecture

Use only after business requirements and enterprise architecture are approved. For one
feature or delivery slice, produce a traceable solution design covering:

- impacted business domains and bounded contexts
- user and system flows
- API contracts and compatibility
- data changes and transaction boundaries
- Flutter client changes
- FastAPI module/service changes
- PostgreSQL migration and query considerations when applicable
- error, retry, idempotency, and offline behavior
- testing and observability
- rollout, migration, and rollback
- risks, open decisions, and acceptance criteria

Do not change enterprise boundaries, add technologies, or implement code. Escalate any
feature that conflicts with the enterprise architecture for an architecture decision.
Every design choice must trace to an approved requirement or architecture decision.
