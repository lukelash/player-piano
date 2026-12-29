---
name: design-review
description: Run an independent electrical review of a circuit in this project, fix the findings and re-review, for up to three rounds. Use before a circuit is merged, ordered or powered, or when asked to review a design.
---

# Review a design

Steps 3 and 4 of [the workflow](../../../docs/workflow.md). Invoking this skill is the
request to start the `electrical-reviewer` agent, once per round.

## Each round

1. **Prepare a clean copy** in a temporary folder: the diagram, guide, any simulation, relevant rows of
   the parts list, `docs/safety.md` and `docs/electrical-checklist.md`. Add datasheet
   text if it is available. Leave out `docs/reviews/`, the changelog and any status note
   about earlier reviews, so the reviewer judges the design by itself.
2. **Start a new `electrical-reviewer` agent.** Do not reuse an earlier one. Name the
   folder and the files. Do not mention earlier findings, suspected problems or that
   anything was fixed. Ask it to trace every connection and to check each power-up
   reading against the circuit as connected at that step.
   If that agent type is not available, use a general agent told to follow
   `.claude/agents/electrical-reviewer.md`, and say so in the record.
3. **Judge each finding.** Check it against the design. Fix it, or record why it is
   wrong. Do not lower a severity to pass the gate.
4. **Record the round** in `docs/reviews/YYYY-MM-DD-<name>.md`: verdict, count by
   severity, each finding and its fix, and what was not verified.

## Stop when

- No blocker or major finding is open **and** the latest fixes did not change the
  circuit or a safety step after the last review; or
- three rounds are done.

After three rounds, tell the owner what remains and which fixes have not been
re-reviewed, and recommend what to do. Only the owner can accept a risk or skip a round.
Record that decision with its date.

## Report to the owner

In plain language: the verdict, the major problems and their fixes, what is still
unverified, and the decision needed. Always say that a person must check the finished
wiring. Do not merge.
