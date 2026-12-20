# mylife

A backend-agnostic facade for managing a life, with agent judgement in
front and a person-specific implementation underneath.

## The idea

Most personal "LifeOS" tools are monoliths: one application owns the
data, the integrations, the interface, and the assistant. Adopting one
means adopting all of it, and leaving means leaving all of it.

mylife separates the layers:

- **Agent judgement in front.** The agent decides what deserves
  attention, what can wait, what to prepare, and what to ask about.
  Judgement is the product surface, not a chat box bolted onto a
  database.
- **A facade in the middle.** A stable contract for the things a life
  contains — commitments, money, health, people, property, work,
  learning, and the rest — expressed as outcomes, not as one vendor's
  schema or one person's filing system.
- **A person-specific implementation underneath.** Each person keeps
  their own data, tools, and habits behind the facade. The facade
  does not dictate where anything lives or which service provides it.

The public repository holds the facade and the judgement layer. No
personal data belongs here; a person's implementation stays theirs.

## Usage

Commands are added as the need arises. The first one manages 401(k)
contributions: per-paycheck deferral, expected match, and after-tax
(mega backdoor) amounts and percentages that exactly fill the limits
over the remaining pay periods.

    python3 -m mylife 401k --pay-per-period 10000 --periods-left 26

Year-to-date amounts, limits, and match rate are options; see
`python3 -m mylife 401k --help`. Personal numbers stay with the
person — they are inputs, never committed here.

## Status

Early design. The first work is settling the facade contract in
outcome language: what the agent may read, what it may prepare, what
it may act on, and what always waits for the person.

## Principles

- The person owns their implementation and their data. Swapping
  either must not require swapping the judgement layer.
- The agent prepares and proposes; consequential action waits for
  the person's decision unless they have explicitly delegated it.
- Every claim the agent surfaces carries its evidence, so a decision
  can be checked rather than trusted.
- Nothing personal is required to use the facade, and nothing
  personal is published with it.

## License

MIT License. See [LICENSE](LICENSE).
