# Learnerly PostgreSQL schema design — v1

Status: `PENDING_USER_APPROVAL`
Plan ID: `learnerly-postgresql-schema-v1`

## Objective

Design a PostgreSQL persistence model for the shared FastAPI backend while preserving
the existing course-read API contracts. This plan is design-only; it does not modify
the backend until explicitly approved.

## Current facts

- The backend currently stores four courses and their lessons in `app/main.py`.
- Existing reads are `GET /api/v1/courses` and `GET /api/v1/courses/{course_id}`.
- There is no PostgreSQL connection, ORM, migration tool, authentication, RBAC, or
  server-side learner profile/progress model.
- The Flutter learner currently uses local SQLite for sign-in, profile, and progress.

## Proposed schema

### `courses`

- `id text primary key` — preserve existing stable identifiers such as `ai` and `java`
- `title text not null`
- `subtitle text not null`
- `category text not null`
- `level text not null`
- `color char(7) not null` with a `CHECK` for `#[0-9A-Fa-f]{6}`
- `attribution text not null default ''`
- `created_at timestamptz not null default now()`
- `updated_at timestamptz not null default now()`

### `lessons`

- `id text primary key` — preserve existing identifiers such as `ai-1`
- `course_id text not null references courses(id) on delete cascade`
- `title text not null`
- `video_id text not null`
- `duration text not null` initially, preserving the current API representation
- `description text not null default ''`
- `position integer not null` with `CHECK (position > 0)`
- unique `(course_id, position)`
- index on `(course_id, position)`

### Future learner tables — separate approval boundary

The following are recommended for server-side synchronization but should not be
implemented under this schema-only approval unless explicitly included:

- `users` — requires an authentication and account-ownership decision
- `enrollments` — learner-to-course relationship
- `lesson_progress` — learner-to-lesson progress, unique `(user_id, lesson_id)`

The current local SQLite login/profile/progress behavior must not be silently replaced.

## API compatibility

The response shape remains unchanged. The repository layer should map database rows to
the existing `Course` and `Lesson` response models. Course ordering should be explicit
and lessons should be ordered by `position`.

## Migration strategy

1. Add PostgreSQL configuration through environment variables with safe startup errors.
2. Add a migration tool and an initial migration creating `courses` and `lessons`.
3. Seed the current in-memory catalogue through a repeatable, explicit seed mechanism.
4. Add repository queries and preserve both existing GET endpoints.
5. Add integration tests against an approved PostgreSQL test environment.
6. Keep rollback to the prior in-memory implementation possible during the transition.

Docker, Kubernetes, AWS, LangGraph, a second backend, authentication, RBAC, and
Flutter architecture changes are out of scope.

## Open decisions before implementation

- SQLAlchemy versus another approved Python database access approach
- Alembic or another migration mechanism
- PostgreSQL version and connection-pool configuration
- Whether server-side users/progress are part of the same implementation plan
- Whether `duration` remains text or becomes a numeric seconds field with an API adapter

## Approval

Implementation must not begin until the user explicitly approves exact plan ID
`learnerly-postgresql-schema-v1`.
