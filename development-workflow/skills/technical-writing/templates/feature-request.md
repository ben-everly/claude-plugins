# Feature Request

```markdown
# <title>

## User story

As a <role>, I want <capability>, so that <benefit>.

## Acceptance criteria

- **Given** <context>, **when** <action>, **then** <outcome>.
```

The card is these three parts and nothing else: no Technical notes,
Dependencies, Open questions, or any other section, and no sentence in a section
beyond what its slot holds. In the reply, nothing precedes the card but the one
line naming its type.

The title names the outcome wanted, not a mechanism someone proposed.

A slot the material does not fill — who wants it, why, what exactly (such as
which system the data comes from), how to tell it landed — says on the card that
it is not yet known. Never invent it, and never move it off the card.

Every outcome the material states becomes a criterion, and nothing else does: an
invented criterion cannot be told apart from an agreed one once it is on the
card. With no outcome stated, the section says so in one line.

## Beside the card

After the card, list what the material holds that the card does not, each item
with where it belongs:

- A known prerequisite: a "blocked by" relation to set on the new ticket.
- A design someone proposed: the card keeps only the outcome it serves.
- A request that holds more than one outcome: the card still holds them all; the
  split is the user's to make, not yours.
- A rejected alternative and its reason, an open question and who can answer it,
  the code involved: a comment on the ticket, or nowhere.

List only what the material holds, as it holds it, with no judgment of your own
added. With nothing to list, the card stands alone.
