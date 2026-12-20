# Facade contract

Status: v0, early design. This document grows one settled decision
at a time. Anything not written here is not decided yet.

## Actors

- **The person** owns their life, their data, and every decision
  that has not been explicitly delegated.
- **The agent** exercises judgement in front: what deserves
  attention, what can wait, what to prepare, and what to ask about.
- **The implementation underneath** is person-specific: their own
  data, tools, and habits, behind the facade. The facade does not
  dictate where anything lives or which service provides it.

## Authority

Every action the agent takes sits at one of four levels:

1. **Read** — look at what the implementation exposes, unasked.
2. **Prepare** — draft, research, and assemble, without committing
   the person to anything.
3. **Act under delegation** — carry out what the person has
   explicitly delegated, within the limits they set.
4. **Wait** — consequential action waits for the person's decision.

Delegation is explicit, scoped, and revocable. Silence is not
delegation.

## Evidence

Every claim the agent surfaces carries its evidence — where it came
from and when — so a decision can be checked rather than trusted.

## Non-goals

- No personal data in the public repository.
- No dictated tools, services, or filing system.
- No monolith: swapping the implementation must not require
  swapping the judgement layer, and the reverse.

## Open, not yet decided

- The life surfaces the facade asks about, and in what order they
  are added.
- What an implementation must answer for the facade to work, and
  what it may keep entirely private.
- How delegation is recorded, scoped, and revoked.
