# Hardware design workflow

How a circuit goes from an idea to a tested build.

| Step | Who | Tool | Result | Move on when |
| --- | --- | --- | --- | --- |
| 1. Define | Owner and Claude | `/define` (planned) | GitHub issue with the goal and requirement IDs | The owner agrees on the goal |
| 2. Design | Claude | `/design-circuit`, `/simulate-circuit` | Diagram, calculations, parts list, power-up steps | Self-check and CI pass |
| 3. Review | `electrical-reviewer` agent | `/design-review` | Ranked findings in `docs/reviews/` | No blocker or major finding is open |
| 4. Fix and re-review | Claude, then a fresh reviewer | `/design-review` | Updated design and record | As step 3 |
| 5. Approve | **Owner** | Pull request | Merge | The owner says yes |
| 6. Buy and build | **Owner** | `/build-guide` (planned) | Photos and measurements | A person has checked the wiring |
| 7. Power up | **Owner** | `/power-up` (planned) | A recorded reading for every step | Every reading matches |
| 8. Learn | Claude | `/test-report` (planned) | Test report, raw data, design changes | Results are saved in the repo |

Planned skills are written just before they are first needed.

## Rules

1. **The designer does not approve its own work.** Every review round uses a new
   reviewer that has not seen the design discussion or earlier findings.
2. **Only the owner** merges, spends money or accepts a risk. Record an accepted risk in
   the review file, with the date and reason.
3. **At most three review rounds.** Then show the owner what remains.
4. **No power until the review is clear:** no open blocker or major finding, or a risk
   that the owner has accepted. A blocker cannot be accepted.
5. **A failed power-up step stops the work.** Go back to step 2.

## When the full workflow applies

| Change | Steps |
| --- | --- |
| Circuit, electronic part, supply or power-up step | All |
| Firmware or software that controls a coil | 2 to 5 and 7; review its safety limits |
| Frame or other mechanical part | 1, 2, 5, 6 and 8 |
| Wording with no technical effect | 5 |
