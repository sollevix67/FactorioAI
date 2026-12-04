# Plan: past blue science, measurably (2026-12-01)

**Status 2026-12-04:** blue science was automated for the first time, at 8 to 10 a minute on two maps, from saves and on
branch `next-fixes`. Still to prove: fresh games, and the ladder rerun. Details and next steps are in evals/LOG.md.

## Where we are

| | Green automated | Oil | Blue researched | Blue automated |
|---|---|---|---|---|
| Free-form bot, Nov 24–25 (4 runs) | 122–172 | 156–266 | 261–407, all 4 | never (one burst) |
| Floorplan bot, Nov 27–Dec 1 (6 runs) | 146–322 | 192–612 | 311–561, 4 of 6 | never |

Over five days there were 180 commits (+31k lines, −1.8k lines), and every measure got worse. The causes are in how we
work, not in any single bug:
1. We changed the bot's design (to the floorplan) while it was stuck at the blue chain, and since then nearly all the
   work has gone into making the floorplan work at all.
2. Every test was a live 8–14 hour run on a new map. Each fix targeted that run's first failure, so the deeper
   failures stayed out of sight, and fixes collided.
3. There was no scoreboard, so we couldn't tell which change helped or hurt.
4. Building is the weak part, not deciding: the overseer diagnoses correctly and the actions fail.
5. Too many parts pull against each other: rules against the overseer, repairs against repairs.

### Is the slower start fine because of the floorplan?

Partly. A floorplan costs time up front: it reserves room, lays the bus and builds blocks at their final size. A later
green is fine if the later stages come faster. They haven't yet. In the floorplan runs, oil and blue also came later,
and science stopped for hours (last run: no green for 380 minutes). So the time a stage takes is still a real signal,
but the full-run minute is the wrong judge. **That is why the evals judge each stage on its own, from a checkpoint,
with a generous budget**, and why the guards (no science dead more than 15 min, no teardowns) matter as much as the
pass bar. The full-run benchmark stays, to show whether the floorplan pays its time back by blue and later.

## How we work from now on (see CLAUDE.md)

- **Evals decide.** Every change names its scenario, has a baseline, runs its suite and passes `compare`
  (evals/README.md).
- **Work on the wall, from checkpoints.** The `blue-chain` scenario starts where plastics is researched and red and
  green run, so each test spends its 2 real hours on blue. Previously that meant 10 hours of replaying the start.
- **The stream shows; it doesn't test.** Only gated code goes live, and mid-run hotfixes get the before/after check.
- **Less code.** Fix or delete before adding, and report lines added and deleted.

## North star and targets

| Measure | Now | Target |
|---|---|---|
| `blue-chain` passes (3 maps, rules profile) | 0/3 (expected) | 2/3, then 3/3 |
| `green-to-plastic` passes | baseline to come | 3/3 |
| `red-to-green` and `boot` passes | baseline to come | all, with science never dead > 15 min |
| `full`: blue automated within 600 min on 3 seeds | 0/3 | 1/3, then 2/3 |
| Science-dead minutes per eval | — | ≤ 15 |

## Phases

Each phase ends with a gate measured on the scoreboard, and nothing moves on until it passes.

### Phase 0: measuring (done today, plus the baseline)
- Built: evals/ (scorer, runner, suites, scoreboard), `--runs-dir`, 8 checkpoints on 3 maps, and 31 old runs
  backfilled.
- **Baseline:** `python -m evals suite ladder --label baseline-1201 --detach` (rules profile, free, about 10 games,
  about 12 real hours with 2 at a time).
- Optional decider baseline: `python -m evals suite blue --profile full --label baseline-1201-full --detach` (about
  $12).
- Gate: the ladder baseline is on the board. That baseline shows which stages fail today and how.

### Phase 1: stop the bot breaking itself (floorplan stability)
These are the failures behind most dead science:
1. **Bus repair guard.** Repair only the live segment's bus. Never pick up a piece that belongs to another site's
   network. No "never placed" alerts for a future segment's bus. Stop a repair that places nothing for 10 minutes.
   (The #50 regression.)
2. **One bus per spine.** A new segment extends the standing bus and never re-lays it. A block is never taken up before
   its replacement runs.
3. **Keep-out corridor.** No power, mines, coal taps or malls on the spine or around the bus head's ports. The ports
   stay reachable by belt and on foot.
4. **Research never idles.** When the queue empties, queue the next roadmap technology.
- Each item gets a checkpoint that shows the failure. Some are from run a4380a: green dies at about minute 436, and
  the segment-2 takeover comes at minute 568.
- Gate: `ladder` no worse anywhere, and science-dead minutes ≤ 15 on `red-to-green` and `green-to-plastic`.

### Phase 2: the blue chain as one block
- One block that makes blue from belts: oil, refinery, plastic and sulfur, steel, advanced circuits, engines, blue
  assemblers. It is designed and checked offline first (atlas `layout/oilzone.py` plus the slot DRC), and placed in the
  floorplan's reserved oil and blue slots. It is never hand-fed and never torn down.
- Its inputs are named plate lines. If the bus can't feed it, it gets its own trunk.
- Gate: `blue-chain` passes on 2 of 3 maps, then all 3.

### Phase 3: whole game, and the floorplan question settled by data
- `full` suite on 3 seeds. Run the same suite with the floorplan off (the free-form path) as an experiment, and keep
  whichever scores better. No arguing from a single run.
- Fewer clashes between deciders:
  - demand counted only for reachable ports, so the rules stop asking for mines nobody can use;
  - the overseer's free-form orders really stand free-form;
  - failures name the blocking entity and a way to clear it.
- Gate: `full` reaches blue automation on 1 of 3 seeds, then 2 of 3.

### Phase 4: beyond blue
- Passing `blue-chain` and `full` games give blue checkpoints. Add `blue-to-purple` and `purple-to-yellow` scenarios
  from them, then a rocket scenario.

## Agents and parallel work

- Each experiment is a branch in its own worktree with its own eval label.
- Up to 3 games run at once (`budget.parallel`), each in its own Docker slot. The stream's slot stays free.
- The main session reviews each diff and its `compare` verdict before merging. A worse result is reverted, not merged.

## What to expect

- **Phase 1:** about 1–2 days of work, then a ladder run overnight.
- **Phase 2:** the real work. Blue on 2 of 3 checkpoint maps within about a week is realistic: the earlier bot already
  got as far as blue research every time, and the chain is a bounded set of about six recipes.
- **Beyond blue:** weeks, built on these same evals.
