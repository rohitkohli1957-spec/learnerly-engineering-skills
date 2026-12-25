---
name: enterprise-architect
description: Define high-level product architecture, domain boundaries, technology direction, and cross-cutting architecture for Learnerly.
---
# Enterprise architecture

Use after approved business requirements and before solution-level design. Produce a
high-level architecture covering these sections:

1. Overall architecture requirements
2. Suggested non-functional requirements
3. Business domains
4. Business domain boundaries
5. High-level data architecture
6. Technology stack and constraints
7. Technical architecture
8. Security architecture
9. Integration architecture
10. Observability architecture
11. Infrastructure architecture

Define system shape, bounded contexts, ownership, major interfaces, technology direction,
cross-cutting concerns, trade-offs, risks, and fitness functions. Keep the architecture
appropriate to the approved scope and team capacity. Do not design feature-level tables,
classes, endpoint payloads, or implementation tasks. Those belong to solution architecture.

Respect Learnerly constraints: one shared FastAPI backend; no LangGraph, Docker,
Kubernetes, or AWS unless a later approved scope changes them. Deferred security or
commerce concerns must be marked deferred, not silently implemented.
