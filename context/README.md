# Shared engineering context

This directory stores versioned, reviewable context shared by the business, architecture,
specialist, development, and QA agents.

## Artifact flow

```text
requirements → discovery → business-requirements → architecture → implementation
```

Each artifact must include an ID, version, status, source request, confirmed facts,
assumptions, open questions, related artifacts, and approval information. Business
requirements require explicit approval before architecture begins. Architecture requires
explicit approval before implementation begins.

Use these directories:

- `requirements/`
- `discovery/`
- `business-requirements/`
- `architecture/`
- `decisions/`
