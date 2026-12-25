# Question Banks

Per-state prompts for the elicitation state machine. Consult the bank for the state you are in. Adapt wording to the stakeholder, and keep every drill attached to *their* concrete example rather than to an abstraction — that is what makes relentless questioning feel collaborative instead of adversarial.

## S0 — Frame
- "If this worked perfectly, what would be different about your day?"
- "Where does your responsibility start and end in this process?" *(scopes the context)*
- "Who hands work to you, and who do you hand it to?" *(upstream / downstream actors)*
- "What is the single most painful part of how this works today?"
- "When something happens, how quickly do you need to know about it — to the day? the second?" *(sets temporal relevance)*

## S1 — Narrate
- "Walk me through a normal case from the very beginning — narrate it, don't summarise."
- "What is the very first thing that happens? Then what? And then?"
- "Show me the most recent *real* example you remember." *(concrete before abstract)*

## S2 — Drill (the relentless battery, per event)
- **Trigger:** "What causes this? Could it start on its own, or does something start it?"
- **Actor:** "Who does this? Could more than one kind of person?"
- **Data in:** "What must be in front of you to do this? Where does it come from?"
- **Rule:** "How do you decide what to do? What would make you decide differently?"
- **Outcome:** "Afterwards, what is different? What was recorded or changed?"
- **Timing:** "How long does this take, and how long *can* it wait?"
- **Identity:** "How do you tell one of these apart from another?" *(entity identity vs. value object)*
- **Tri-temporal:** see [TRI-TEMPORAL.md](./TRI-TEMPORAL.md) for the three when-questions.

## S3 — Branch (mine exceptions — highest-value output)
- "You said *usually* — when is it not usual?"
- "What is the worst version of this you have seen?"
- "What happens if the data is missing / the person is unavailable / it is rejected?"
- "Is there a special case for a VIP / a large amount / a first-timer / a weekend?"
- "What do you do when the process itself is wrong?"

Each distinct answer → push a new `pending` branch to `queue.jsonl`.

## S4 — Define (ubiquitous language & boundaries)
- "You used the word **X** — what counts as an X, and what looks like one but isn't?" *(forces the non-example)*
- "Is an **X** always tied to exactly one **Y**, or can it have several?" *(cardinality → aggregate shape)*
- "Does **X** mean the same thing to [other team] as it does to you?" *(vocabulary collision → bounded-context seam)*
- "When you say it is *done*, what specifically makes it done?"

## S5 — Reflect (confirm; flush errors)
- "Let me play this back in your words: […]. Where did I get it wrong?"
- "I'll state a rule — tell me if it is ever false: *every time A, then B.*"
- "If I built exactly what you described, what is the first thing that would break in real life?"
