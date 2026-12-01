# Eval log

One entry per change that was measured, newest first. Each entry gives:
- what changed and why (the scenario it targets);
- the commands run;
- the `compare` verdict, with the key numbers;
- the decision: kept, reverted or reworked.

Keep entries short; the numbers are in results.jsonl.

## 2026-12-01: eval system set up, baseline

- **Why:** for five days we judged changes by watching single live runs on different maps. The floorplan runs got
  worse than the older free-form runs, and we couldn't tell which change did it.
  - Free-form runs (Nov 24–25) researched blue at 261–407 game minutes.
  - Floorplan runs (Nov 27–Dec 1) researched blue at 311–561, or never.
  - No run ever automated blue.
  - See docs/run-a4380a-review.md and docs/progress-plan.md.
- **Built:**
  - evals/ (scorer, runner, suites, scoreboard);
  - `--runs-dir` for local-run;
  - the monitor skips runs/eval;
  - 8 checkpoints on 3 floorplan maps.
- **Backfill:** 31 earlier runs scored as `full` (profile `stream`, labels `history-free` and `history-zones`).
- **History compare** (`python -m evals compare history-free-1124 history-zones --profile stream`):
  - full-game median 2280 points free-form (7 runs) vs 1780 floorplan (7 runs);
  - floorplan science dead up to 233 min;
  - verdict: worse.
- **Smoke** (2 games at once, rules profile):
  - fresh boot played normally;
  - the resume from checkpoint plastics-d1de4b kept red 17 and green 16/min, the same as at the save.
  - Two scorer bugs were found and fixed:
    - rows lost their status;
    - a resumed game counted its pre-checkpoint totals. Checkpoints now carry base.json.
- **Baseline:** `python -m evals suite ladder --label baseline-1201 --detach` (rules profile), started after this
  commit.
