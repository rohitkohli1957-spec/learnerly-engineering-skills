# Tri-Temporal Capture

We capture **tri-temporal** facts: for every time-bearing fact, three distinct states. This is a deliberate choice above the common bi-temporal default — bi-temporal (happened + entered) silently loses *when the organisation learned of the fact*, which is often the legally and financially load-bearing answer to "what did we know, and when did we know it?"

## The three states

| State | Question it answers |
|-------|---------------------|
| `business_change_state` | When did this actually happen in the real world? |
| `organization_receipt_state` | When did the organisation first receive / learn of it? |
| `change_entry_state` | When was it entered into the data resource? |

## Drilling questions (S2 addendum)

For each time-bearing event, ask all three, then probe the gaps:

- "When did this actually happen out in the world?" → `business_change_state`
- "When did you first find out about it / receive it?" → `organization_receipt_state`
- "When did it get recorded in the system or the records?" → `change_entry_state`
- "Can these three differ? By how much? What happens in the gap — and does anything depend on the gap?" → surfaces reporting latency, backdating, and legal/financial exposure

## Temporal relevance

At S0, set the smallest relevant unit of time for this domain (calendar day? clock second?) and record it in `state.json`. Capture each of the three states at that granularity — no finer than the domain needs, no coarser than it can tolerate.

## Capture rule

Every time-bearing event in `events.md` carries the tri-temporal block (see EVENTS-FORMAT.md). If a state is genuinely not applicable, record `n/a — {one-line reason}`. Never leave a state blank — a blank is indistinguishable from "not yet asked", and the completion criteria treat it as unsaturated.
