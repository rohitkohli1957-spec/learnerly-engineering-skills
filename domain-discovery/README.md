# okf-domain-elicit

An agent skill that conducts a structured, **resumable domain-elicitation interview** and emits an OKF knowledge bundle — ubiquitous language, tri-temporal domain events, business rules, and a context map — as the interview runs.

Use it to map a domain, elicit knowledge from a non-technical stakeholder, or run a domain-discovery / event-storming session that survives across agent sessions.

## Install

Via the [skills](https://skills.sh) CLI (works with Claude Code, Cursor, Codex, and other agents):

```sh
npx skills add NickMoignard/okf-domain-elicit
```

Or manually, for Claude Code:

```sh
git clone https://github.com/NickMoignard/okf-domain-elicit.git ~/.claude/skills/okf-domain-elicit
```

## Use

Invoke the skill and give it a topic:

```
/okf-domain-elicit onboarding flow for wholesale customers
```

The skill then:

1. **Creates a session workspace** at `.interview/<topic-slug>/` in your project. All interview state lives on disk, so you can stop and resume across sessions and context windows — on re-invocation it reads `state.json` and the branch queue and picks up exactly where it left off.
2. **Walks a state machine** — Frame → Narrate → Drill → Branch → Define → Reflect — eliciting one concrete story at a time and drilling each event for its trigger, actor, data, rule, outcome, timing, and identity.
3. **Emits the OKF bundle as it goes** (never batched at the end):

   | File | Contents |
   |---|---|
   | `index.md` | Bundle root mapping the artefacts |
   | `glossary.md` | Ubiquitous language — every term with a non-example |
   | `events.md` | Domain-event timeline with tri-temporal facts |
   | `rules.md` | Business rules with examples and exceptions |
   | `context-map.md` | Bounded contexts and their relationships |

The finished bundle is a hand-off artefact — feed it to downstream skills (e.g. PRD or issue generation).

## The three governing ideas

- **Saturation** — a line of questioning is only done when the answer is concrete, bounded, exemplified, and exception-tested, and spawns no new thread.
- **Branch queue** — every unexplored case ("what else could happen here?") is pushed to an on-disk queue and worked until empty. Nothing is dropped.
- **Tri-temporal facts** — every time-bearing fact records *when it happened*, *when the organisation received it*, and *when it was entered*. See [TRI-TEMPORAL.md](./TRI-TEMPORAL.md).

## Repository layout

- [SKILL.md](./SKILL.md) — the skill itself: state machine, probing reflex, queue protocol, completion criteria
- [QUESTION-BANKS.md](./QUESTION-BANKS.md) — the full prompts for each interview state
- [TRI-TEMPORAL.md](./TRI-TEMPORAL.md) — the tri-temporal model for time-bearing facts
- `*-FORMAT.md` — output specifications for each bundle artefact ([bundle root](./BUNDLE-FORMAT.md), [glossary](./GLOSSARY-FORMAT.md), [events](./EVENTS-FORMAT.md), [rules](./RULES-FORMAT.md), [context map](./CONTEXT-MAP-FORMAT.md))

## License

[MIT](./LICENSE)
