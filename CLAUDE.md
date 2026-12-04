# FactorioAI freeplay: how to work on this repo

Real headless Factorio (Docker) plus a Python arena (`arena/`) and the bots (`bots/`). The main bot is the **brain**
(`bots/brain/`). It runs a crew that builds; three Claude deciders (overseer, strategist, assessor) plus rules choose
what to build; and a floorplan (`zones.py`: a bus with slots for blocks) lays out the base. It plays `freeplay-open`
(from nothing toward a rocket) live on the stream (`stream/`). Blue science was first automated on
2026-12-04, from saves only. The current wall is **blue from a fresh world**. The plan is in docs/progress-plan.md, and
the latest state is in evals/LOG.md.

## The one rule: measure every change

Progress is measured by the evals in `evals/` (read evals/README.md), not by watching a live run. A change to the bot
is done only when the scoreboard shows it is no worse, and better where it was aimed.

1. **Name the scenario the change is for** (`evals/config.yaml`: boot, red-to-green, green-to-plastic, blue-chain,
   full).
   - If no scenario or checkpoint shows the problem, make one first: `python -m evals scan RUN`, then
     `python -m evals checkpoint add RUN:SAVE`.
   - A problem seen once in a live run, that you can't reproduce from a checkpoint, isn't ready to fix.
2. **Have a baseline.** That means results for those scenarios at the parent commit, with the same profile.
   - Check with `python -m evals board`.
   - If there are none, run them first: `python -m evals suite NAME --label base-<what> --detach`.
3. **Make the change with targeted unit tests:** `.venv\Scripts\python -m pytest -q -p no:cacheprovider tests/<file>`.
   Keep tests short. No whole-suite or real-game runs as "tests".
4. **Run the scenario's suite on the change:** `--label <what>`, profile `rules` unless the change is about the
   deciders.
   - A change to building, layout, the floorplan or logistics also runs the `ladder` suite before it is pushed.
5. **Compare:** `python -m evals compare base-<what> <what>`.
   - It must say "no worse". If it is worse anywhere, fix or revert; never push it "to see on stream".
6. **Write it down:** add an entry to evals/LOG.md (what, why, numbers, decision), and put the eval label in the commit
   message.

Results in `evals/results.jsonl` are append-only. Don't change a pass bar, a budget, a guard or the scorer
(`evals/score.py`) to make something pass, unless the user OKs it. If they do, note it in evals/LOG.md, because old
and new rows stop being comparable.

## The live stream is not the test bench

- **Only code that passed steps 4–5 goes on the stream.** The stream runs `runs/local/<run>`, slot `freeplay-slot0`,
  with the watchdog API on :8740.
- **A mid-run self-upgrade** (restart with new code, "Self-upgrade #n" scene) needs the same eval evidence.
- **An emergency hotfix** (a crash, or a bot stuck in a loop) may skip the evals. Afterwards:
  - compare **every** science's machine-made rate over 20 game minutes before and after;
  - check the live sites still have their buildings;
  - if any science rate halves, roll back.
  - Run a4380a shows why: upgrade #50 picked up the live bus and killed green science, and only red was being watched.
- **Never restart or reload the live run without the user's OK.** Never kill processes by matching `local-run`: that
  also hits the stream. Use `python -m evals stop` for evals, and run ids for anything else.

## Prefer less code

- The brain is about 35,000 lines, and most failures come from parts working against each other: repairs undoing
  repairs, rules and the overseer forbidding each other, three buses on one spine.
- Before adding a mechanism, look for one to fix or remove. Say in the commit how many lines it adds or deletes.
- A fix for one symptom in one run must not add a new special case that other parts then fight.

## Standing constraints

- **Stock game only.** Never change server rules, Lua limits or task settings (observe radius and range included) to
  help the bot. Fix the bot.
- **Secrets:** never print, log or commit `secrets/`, `.env`, API keys or the phone token. Never commit `runs/`,
  `.claude/`, `bots/po.out` or `config/eval-worker*.yaml`.
- **Model spend:** a daily cap in `.env` is shared by the stream and the evals. The evals' own cap is
  `budget.eval_daily_usd`. Use the `rules` profile unless the deciders are the point.
- **Long processes:** start them detached (`--detach`, or WMI): the Claude app's updates kill processes a session
  started.
- **Git:** pushing bot code to walrider1/FactorioAI is pre-approved. Never push to tesserac-ai repos. Author
  `walrider1 <55489436+walrider1@users.noreply.github.com>`.
- **Ten eval games at once at most** (`budget.parallel`). Check `python -m evals status` before starting more.

## Where things are

| Area | Path |
|---|---|
| Bot entry, goal loop | `bots/brain/bot.py`, `brain.py` |
| Building actions | `bots/brain/crew.py` (largest file) |
| Floorplan: bus, slots, segments, build order | `bots/brain/zones.py`, `slot_grow.py`, `build_order.py` |
| Deciders | `overseer.py`, `assess.py` (rules and assessor), the strategist in `brain.py`, `agenda.py` |
| Bot saves (state not in the game) | `bots/brain/persist.py` |
| Arena (runs, gateway, slots, monitor) | `arena/` (`arena local-run --help`) |
| Stream automation | `stream/watchdog.py` |
| Run reviews and plans | `docs/` |
