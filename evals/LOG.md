# Eval log

One entry per change that was measured, newest first. Each entry gives:
- what changed and why (the scenario it targets);
- the commands run;
- the `compare` verdict, with the key numbers;
- the decision: kept, reverted or reworked.

Keep entries short; the numbers are in results.jsonl.

## 2026-12-02: baseline results (commit eb3a187)

**Rules ladder** (`baseline-1201`, 10 evals, no LLM): **0 of 10 passed**.
- The failure common to every stage: **red/green science that was running dies**. In 9 of 10 games a science was
  dead for more than 15 min, and in 6 games for more than 100 min.
- Per stage:

  | Stage | Map | Target reached (min) | Dead science (min) | Failed goals (min lost) | Notes |
  |---|---|---|---|---|---|
  | boot | 315719412 | never | none | 7 (1) | red-tech researched but red never automated in 150 min; 3 teardowns |
  | boot | 828074920 | 117 | red 13 | 9 (4) | met the target; failed the guard on 1 teardown |
  | red-to-green | d1de4b | 37 | red 127, green 112 | 12 (11) | green ran, then both died |
  | red-to-green | 3682a2 | 85 | red 11, green 26 | 20 (5) | 2 teardowns |
  | green-to-plastic | d1de4b | never | red 197, green 197 | 7 (101) | science died at once; no oil |
  | green-to-plastic | 3682a2 | never | red 16, green 57 | 42 (31) | reached oil, plastics and blue-tech at 97 min, but no plastic-bar output |
  | green-to-plastic | 148b5e | never | red 135, green 128 | 45 (33) | 4,660 goals: a goal loop |
  | blue-chain | d1de4b | never | red 168, green 100 | 10 (121) | |
  | blue-chain | 3682a2 | never | green 114 | 81 (156) | |
  | blue-chain | 148b5e | never | red 29, green 69 | 46 (25) | 2,711 goals: a goal loop |

**Deciders on the blue stage** (`baseline-1201-full`, Claude deciders, $14.46 in total): **0 of 3 passed**, and no
game made a blue pack.

| Map | Played (min) | Dead science (min) | Failed goals (min lost) | Forbids | Teardowns | Spend | Notes |
|---|---|---|---|---|---|---|---|
| 148b5e | 145 (ended early) | green 29 | 26 (36) | 4 | 0 | $3.19 | best game: plastic 28/min, engines 12/min and steel 15/min at the end; green died |
| 3682a2 | 210 (ended early) | green 141 | 47 (152) | 20 | 4 | $6.65 | |
| d1de4b | 240 | red 193, green 145 | 29 (86) | 18 | 1 | $4.62 | |

- The deciders get further on the blue chain than the rules: plastic, engines and steel all run on map 148b5e.
- The problem is the same either way: green science dies.
- Two games ended early, most likely on the per-eval spend caps.

**What this means:** keeping running science alive (Phase 1: bus repair, one bus per spine, research never idles)
comes before any blue-chain work. Next: the bus-repair fix (0c0f9af) on the rules ladder, label `bus-guard`.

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
