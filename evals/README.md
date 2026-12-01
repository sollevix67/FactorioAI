# Evals: measured progress for the brain bot

The bot gets better only if we can measure each change. This folder holds that measure. The bot plays real games
from fixed starting points, and each game is scored against a pass bar. Every result goes onto one scoreboard.

## The ladder

Each scenario starts at one stage and must reach the next. A floorplan costs time up front and pays it back later.
So each stage is judged on its own, from a **checkpoint** (a saved game where that stage really runs). It is not
judged by the minute the stage is reached in a whole run.

| Scenario | Starts from | Budget (game min) | Passes when (machine-made only) |
|---|---|---|---|
| `boot` | a fresh world (fixed seeds) | 150 | red ≥ 5/min over 20 min |
| `red-to-green` | a checkpoint where red runs | 180 | green ≥ 10 and red ≥ 5/min over 20 min |
| `green-to-plastic` | a checkpoint where red and green run | 240 | plastics researched, plastic ≥ 10/min, red/green kept |
| `blue-chain` | a checkpoint with plastics researched | 240 | blue ≥ 5/min over 30 min |
| `full` | a fresh world (fixed seeds) | 600 | blue ≥ 5/min; also scored in milestone points |

**Guards** apply to every stage. A science that was running must never stop for more than 15 minutes, and no working
block may be torn down. An eval that meets its bar but breaks a guard does not pass.

**Profiles:**
- **`rules`** (the default): no model at all. It is free and less noisy, and it tests building, layout and the
  floorplan.
- **`full`**: the stream's Claude deciders, with a spend cap per eval. Use it for changes to the deciders and for the
  last check before the stream. Today's full-profile spend is capped by `budget.eval_daily_usd`.

## Commands (run from freeplay/)

```
python -m evals status                                      what is running
python -m evals suite blue --label "bus-guard" --detach     a suite in the background (3 games at a time)
python -m evals run blue-chain --checkpoint plastics-d1de4b --label try1
python -m evals compare baseline-1201 bus-guard             no worse? (label or commit prefix)
python -m evals board                                       rewrite and print SCOREBOARD.md
python -m evals stop                                        ask every running eval to save and stop
python -m evals scan [RUN]                                  which saves are good checkpoints, and for what stage
python -m evals checkpoint add RUN:SAVE --id plastics-xyz --note "..."
python -m evals score runs/local/RUN --scenario full --label stream-1203 --record   score a stream run
```

## Where things are

| What | Where | In git? |
|---|---|---|
| Scenarios, profiles, suites, budgets | `evals/config.yaml` | yes |
| Checkpoint library (what each one is) | `evals/checkpoints.yaml` | yes |
| Checkpoint files (game save and bot memory) | `runs/eval/_checkpoints/<id>/` | no |
| Every result, append-only | `evals/results.jsonl` | yes |
| The scoreboard, generated | `evals/SCOREBOARD.md` | yes |
| What was tried and what it showed | `evals/LOG.md` | yes |
| Eval games and their logs | `runs/eval/<run>/`, `runs/eval/_logs/` | no |

- The stream's monitor and watchdog never look at `runs/eval`.
- Each parallel eval game has its own Docker slot: container prefix `fpeval<N>`, its own ports, and
  `config/eval-worker<N>.yaml`.
- The stream keeps `freeplay-slot0`.

## Checkpoints

A checkpoint is a save from a game where its stage was healthy at that moment. `scan` measures this from the run's own
production stats. A save also carries the code path its world began with, which matters because older floorplan
worlds keep older behaviour. To keep checkpoints current:
- when an eval game passes a stage, `scan` its run in `runs/eval` and add its save at the next stage as a new
  checkpoint;
- retire old ones from the suites when the floorplan's format changes;
- `boot` and `full` start fresh and always test the newest code.

## Noise

Games vary: the model's answers, real-time timing, and the map. So:
- run each scenario on 2–3 checkpoints and read pass counts, not a single game;
- judge a change by `compare` against a baseline run **at the parent commit with the same profile**;
- if a result surprises you, run it again before you believe it.
