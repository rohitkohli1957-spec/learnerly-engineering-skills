# Learnerly shared engineering skill registry — Plan v2

Status: `PENDING_USER_APPROVAL`
Plan ID: `learnerly-agent-skill-setup-v2`

## Requirement summary

Create one central, versioned repository of reusable Agent Skills and native Codex specialist agents. Make the same skills and roles available while working in Learner, Instructor, and the shared Backend repositories. The registry must not live inside any application repository and must not create another backend or alter product business logic.

## Business objective

Give the Orchestrator and specialists consistent architecture, Flutter, PostgreSQL, Python/FastAPI, and test guidance across the Learnerly codebase. Keep skills reusable and load them only when relevant. The Orchestrator must prepare a versioned plan, wait for explicit approval, and delegate implementation only after approval.

## Inspected current state

- Workspace: `/home/pratik/Documents/Elearning` contains `learnerly-mobile` and `ElearningBackend`; no Instructor app checkout was found. Connected GitHub search under the known owner also found no Instructor repository.
- Backend: a single FastAPI app with `/health`, `GET /api/v1/courses`, and `GET /api/v1/courses/{course_id}`. Course data is in memory. `requirements.txt` contains FastAPI and Uvicorn; the code has no PostgreSQL integration, auth/RBAC, or migrations.
- Learner: Flutter app calls the shared course API. Local sign-in/profile/progress use SQLite and no access token is sent to the backend.
- Codex: local CLI reports version `0.114.0`; native subagent collaboration is available. Current official docs support project TOMLs under `.codex/agents/` and user-level agent TOMLs under `~/.codex/agents/`. Skills can be discovered from user-level `~/.agents/skills/` or project `.agents/skills/`.
- Existing DBA skill: currently installed at `ElearningBackend/.agents/skills/dba`; the central registry should make its relevant guidance available globally and preserve its MIT attribution.

## Architecture decision

Use a standalone repository/directory named `learnerly-engineering-skills` as the canonical registry. Keep it beside the three app repositories, never nested inside Learner, Instructor, or Backend.

The canonical repository stores skills and agent definitions. A small install/sync command installs the pinned skills to the user-level `~/.agents/skills/` directory and agent TOMLs to `~/.codex/agents/`. This makes one copy available across the user’s repositories without adding skill copies or skill runtime code to each application. Future team members can clone the canonical repository and install the same pinned set in their own Codex user scope.

This is a Codex engineering setup, not an app-facing AI service. No LangGraph, app API endpoints, model gateway, Docker, Kubernetes, AWS, or product database/auth changes are part of this plan.

## Target canonical structure

```text
learnerly-engineering-skills/
  skills/
    architecture/software-architect/SKILL.md
    flutter/flutter-architecture/SKILL.md
    flutter/flutter-testing/SKILL.md
    database/postgresql-design/SKILL.md
    database/postgresql-performance/SKILL.md
    backend/python-best-practices/SKILL.md
    backend/fastapi-best-practices/SKILL.md
    backend/pytest/SKILL.md
  .codex/agents/
    orchestrator.toml
    solution-architect.toml
    flutter-architect.toml
    backend-architect.toml
    database-architect.toml
    flutter-developer.toml
    backend-developer.toml
    qa-engineer.toml
  governance/
    approval-policy.md
    agent-permissions.md
    engineering-standards.md
  plans/{pending,approved,completed}/
  sources/manifest.yaml
  scripts/install_registry.py
  scripts/validate_registry.py
  README.md
```

The `skills/` folders follow Agent Skills structure (`SKILL.md`, optional references/scripts). The registry manifest records source URL, full commit SHA/tag, license, version, adaptation notes, and installed destination. Only validated skill directories are installed. Skill scripts are inspected before installation and are not run by the sync tool.

## Candidate source audit

No third-party skills have been copied into the central registry yet. Before inclusion, pin immutable source SHAs and validate all selected manifests and linked resources.

| Area | Candidate | Audit status and plan |
|---|---|---|
| Architecture | `suleyman/fullstack-agent-skills`, `skills/fullstack-architect/SKILL.md` | Repository MIT. Candidate file frontmatter needs validation at the pinned commit; tailor for Learnerly and preserve attribution. |
| Python/FastAPI | `suleyman/fullstack-agent-skills`, `skills/python-fastapi/SKILL.md` | MIT; reported frontmatter version `1.0.0`. It assumes async SQLAlchemy/Alembic/JWT and Docker-based DB testing. Treat those as choices, not project facts; retain the no-Docker rule and inspect the actual backend before advising. |
| PostgreSQL | `suleyman/fullstack-agent-skills` PostgreSQL skill; optionally selected ideas from Supabase `skills/supabase-postgres-best-practices` | Fullstack repo MIT. Supabase repo MIT; its skill metadata says `1.1.1` while the changelog reports `1.6.0`. Pin and verify before including; remove Supabase-specific assumptions. Also reconcile the already-installed `u1pns/skill-dba` MIT skill without duplicating guidance. |
| Flutter | Selected architecture and test skills from `flutter/agent-plugins/skills/` | Repository BSD-3-Clause. Candidate Flutter architecture skill prescribes MVVM/ChangeNotifier; adapt it so existing app patterns take priority. Skill-level semantic versions are absent, so record source SHA and file hash. |
| Pytest | Create a Learnerly-specific skill informed by official/project practices, or use a candidate with a verified license | `rhenter/agent-skills` has useful FastAPI/Postgres/Pytest candidates, but no root license was found; exclude its content until licensing is clarified. |
| Additional discovery | `msajja5/agent-skills` | Use only to discover upstream sources. Its root MIT license does not grant a blanket license to the skills it indexes. |

## Agent-to-skill mapping

| Agent | Skill mapping |
|---|---|
| Orchestrator | Software Architect; selects specialist roles and relevant skills |
| Solution Architect | Software Architect |
| Flutter Architect | Software Architect; Flutter Architecture; Flutter Testing |
| Backend Architect | Software Architect; Python Best Practices; FastAPI Best Practices |
| Database Architect | Software Architect; PostgreSQL Design; PostgreSQL Performance |
| Flutter Developer | Flutter Architecture; Flutter Testing |
| Backend Developer | Python Best Practices; FastAPI Best Practices; Pytest |
| QA Engineer | Flutter Testing; Pytest; relevant architecture/API skills |

## Proposed tasks and dependencies

1. Obtain the Instructor repository URL or local path and inspect its app/API/auth integration. The central registry can be prepared without it, but cross-repository setup cannot be declared complete until that inspection and discovery verification are done.
2. Pin candidate sources to commit SHAs; verify each selected `SKILL.md`, references, scripts, and licensing. Exclude unclear-license content.
3. Build the standalone canonical skill repo with its curated skills, source manifest, notices, validation, and user-scope install/sync command.
4. Add the eight native Codex agent TOMLs and governance/engineering standards to the canonical repo. Keep architect instructions read-only in planning; developer roles only execute approved tasks.
5. Implement approval governance: versioned plans, exact approval IDs, no delegation or changes before approval, and a new approval after any material scope change. Use `plans/pending/`, `plans/approved/`, and `plans/completed/` in the canonical repo.
6. Validate frontmatter, references, source manifest, agent TOML parsing, installation paths, and skill/agent discovery in a trusted Codex session.
7. Demonstrate a planning-only request that creates a pending plan and waits for approval. Do not claim enforcement beyond agent instructions and user workflow; TOMLs cannot provide a hard security boundary.

## Affected repos and expected changes

- **New central repo:** `learnerly-engineering-skills/` — canonical skills, agents, governance, source manifest, plan records, installer, validator, and usage docs.
- **Learner app:** no application source changes. Its Codex session can use user-level installed skills/agents.
- **Backend:** no application source/API/database changes. Its Codex session can use the same user-level installed skills/agents. Existing untracked `ElearningBackend/.agents/skills/dba` should be reconciled after the canonical copy is validated; do not silently delete or replace it.
- **Instructor app:** unknown until repository is supplied; no changes planned before inspection.
- **User-level install:** `~/.agents/skills/` and `~/.codex/agents/` are outside the workspace and require an approved write step. The central repo remains the source of truth; updates are explicit syncs and pinned in the manifest.

## API and database impact

None. This is not a third backend or a product runtime. Existing APIs and database behavior remain unchanged. The current backend has no PostgreSQL integration, so the PostgreSQL skill must state that as a discovered fact rather than assume a schema implementation.

## Testing and acceptance criteria

- Every installed skill has valid required Agent Skills frontmatter and all local references resolve.
- Manifest entries pin exact source SHAs, include license/attribution, and record adaptations.
- Installer syncs only approved skill directories and agent files into user-level Codex directories; it does not execute downloaded scripts.
- All eight TOMLs parse and have unique names, descriptions, and developer instructions with the requested skill mapping.
- In a trusted Codex session, skills and custom roles are discoverable from both available repos; verify named-agent selection rather than infer it from valid TOML alone.
- Planning-only demo creates a versioned pending plan and stops for approval without changing app files.
- Instructor repo is inspected and discovery checked before declaring three-repository completion.
- Learner/backend API and business behavior remain unchanged.

## Risks and limitations

- Instructor repository is not available yet.
- Current CLI `0.114.0` and this session expose subagent tools, but this session’s `spawn_agent` tool does not select a named custom role. Named role operation must be verified in the installed Codex client.
- The approval workflow is procedural guidance, not a platform-enforced lock. Users remain the approval authority.
- User-level install writes outside this workspace and will require explicit permission at implementation time.
- Agent custom definitions are user-level after sync; they apply across these repositories for this Codex user, not automatically to other team members. Other developers need their own install/sync.

## Testing strategy

Run the registry validator, a temporary-directory install/sync test, agent TOML parsing, skill reference/frontmatter checks, and a planning-only Codex session. Use the installed client to verify actual discovery/selection. Do not run learner/backend app tests unless a later change touches app code; this setup should not.

## Complexity estimate

Medium. The implementation is a central repository, curated skill packaging, a small sync/validation tool, eight agent TOMLs, and discovery/approval workflow checks. Instructor integration discovery is still outstanding.

## Approval

Plan version: `learnerly-agent-skill-setup-v2`.

Implementation must not begin until this exact plan version is explicitly approved. The Instructor repository/path is still needed before the plan can claim full three-repository inspection and completion.
