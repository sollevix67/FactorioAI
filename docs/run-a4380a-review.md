# Run 20261201-132334-a4380a: review and introspection

The stream was ended gracefully on 2026-12-01. The bot saved at game minute 830 (`m00830-stop-220111`), and the
stream is off with OBS on Starting Soon. Seed 757466790. Self-upgrades #49 and #50 (and #50b) ran during this run.

## Result in one paragraph

The bot played 830 game minutes and researched 21 technologies. It got as far as the oil milestone (pumpjacks, minute
612) but never built a refinery. Red science was automated at minute 79 and green at minute 322. Blue never started.
For the last 380 minutes no machine made green packs, and for the last 280 minutes no machine made red packs. Plates
were not the problem: the iron and copper mines and smelters at the end are full and backed up. Every science block
starved while the plates it needed sat on belts that went nowhere. **The base broke at the bus and was never put back
together.**

## Timeline

| Game min | What happened | Science made by machines (/min) |
|---|---|---|
| 0–79 | Bootstrap: burner mines, steam, labs, red factory. Red automated at 79. | red 1–3 |
| 95–156 | **Power death spiral.** Station 9 lifted belt coal with electric inserters, so a dip in power stopped its own coal, and that happened four times. About 60 minutes of brownout. | red 2–8 |
| 102–322 | **Green researched but not automated for 220 minutes.** One bus underground at (-37.5, 38.5) was missing. Repair could not see it (observe cap) and the deciders' `act` crashed on coordinates. A gear copy the bus relied on was never built. Labs ran on hand-made green. Upgrade #49 at minute 291 built the gear copy. | red 10–29, green 0 |
| 322–443 | **The only good stretch.** Green at 16–33/min and red at 6–12/min. 17 technologies. | red 6–12, green 16–33 |
| 357–433 | One goal (replace site 52 with an inserter factory) walked for plates for 76 minutes and then failed. | |
| 433 | Upgrade #50 loaded (bus check, power rule, and more). | |
| **436–445** | **#50 broke the live bus.** Its repair of site 55 (segment 3's planned bus, which overlaps segment 1's) picked up about 45 working belts and undergrounds of the live bus to lay its own pieces. **Green fell from 33/min to 0 by minute 461 and never came back.** The repair then walked for 97 minutes on about 790 pieces that could not be placed. | red 12, green 0 |
| 433–541 | The research queue sat empty for about 100 minutes. | |
| **568** | **Segment 2 took over the bus.** It took up 524 bus pieces plus the second circuit and gear blocks, and laid the new bus (site 76). The new bus head's input ports at (-8, -25) and (-8, -21) are walled in by station 36's coal taps, so no belt can reach them. **Red fell to 0.** | red 0, green 0 |
| 568–830 | The overseer gave the same correct diagnosis ten times ("routing, not supply"). Every lever failed: trunk ("no unfed port"), link ("no belt route"), repair ("cannot_place"), removing station 36 (over budget), and free-form science factories (built, but they could not be linked). The character got boxed in five times. Labs ran on hand-made packs. | 0 |

## Why we didn't advance: the root causes

### 1. One fragile bus carries all science, and the bot breaks its own bus
The zones floorplan sends every intermediate down one bus, with no second route. A single missing piece stops every
science block downstream. Worse, each new segment **re-lays** the bus instead of extending it: sites 27, 55 and 76 are
three buses planned over the same spine tiles. Repairing one undoes another (the repair of site 27 at minute 572 finds
"a belt is already there", left by site 55). The segment-2 takeover at minute 568 is the era-changeover teardown that
docs/blue-science-stall-analysis.md already named as the blocker. Its fix (Phase 3B: one peak-sized design, grown in
place, make-before-break) is planned but not built.

By contrast, the two old free-form red factories (sites 14 and 20), linked straight to plate lines, made red the whole
run until the bus took over their plates.

### 2. The deciders diagnose correctly but have no lever that works
The overseer named the real fault every time: the bus cut at minute 180, the dead bus segment at 299, and the
unreachable head at 659–797. Diagnosis was not the bottleneck; carrying it out was.
- **64 of 278 goals failed**, costing 181 game minutes.
- **9 goals ran 20 minutes or longer**, 364 minutes in all, and most achieved nothing.
- Failure reasons are vague: "no room", "no belt route", "no unfed port", "diagnosed (unknown): no measurable cause".
  None names the blocking entity or proposes how to clear it, so the deciders reorder the same thing.
- The overseer's "free-form, off the bus" factories were merged into slot blocks at minutes 284–294, or built and then
  left unlinked at minute 759. The escape hatch did not work.

### 3. The base around the bus head is congested
Non-zone builds (power stations 9 and 36 with their coal taps, smelter columns, mines) went wherever they fitted, often
right beside the bus head. The result:
- the head ports were walled in;
- the character was boxed in or out of reach of station 9's chests (5 dig-out "fix" events);
- "no room for a row of electric drills near the base";
- "no free side of the coal chest for a belt" at station 92.

Nothing reserves a keep-out corridor for the spine and its head.

### 4. Rules and overseer fight instead of cooperating
The rule floor keeps proposing iron and copper outposts, gear factories and steam, because "ports want 1,698/min iron"
against 112 made. That demand counts ports nobody can reach, so the number is inflated. The overseer forbade these
**35 times** with 13 overrides, and 14 goals were dropped as forbidden. My new power rule from #50 was vetoed within
minutes. Each such cycle burns a decider call and a goal slot.

### 5. Research was left idle
After green automation, the research queue was empty from about minute 433 to 541, and later the labs sat on
solar-energy, which the roadmap does not need. Nothing queues the next roadmap technology on its own when the queue
empties.

### 6. My self-upgrades: one good, one harmful
- **#49 (build the segment copy the bus draws on) worked.** Green started at minute 322.
- **#50 caused the collapse.**
  - Its bus repair ran on site 55, a bus for a segment that was not live yet.
  - Its new `_take_wrong` picked up "wrong" pieces on that plan's tiles. Those were the live bus.
  - It also ran 97 minutes on pieces that could never be placed.
- **The tests didn't catch it.** They use one bus per fixture and have no overlapping segments.
- **I didn't spot it in game.** After #50, I checked red and copper but not green. Copper plate looked "low" at
  10/min, but that was backpressure from green's death, not a shortage.

## What to fix, in order

1. **Guard the bus repair (#50 regression).**
   - Repair and check only the live segment's bus.
   - Never pick up a piece that belongs to another site's working network.
   - Never raise "never placed" alerts for a future segment's bus.
   - Cap a repair by progress: stop if nothing is placed in 10 minutes.
2. **One bus per spine.** Later segments extend the standing bus; they never re-lay it or take up a working block
   before its replacement runs. This is the blue plan's Phase 3B, make-before-break.
3. **A keep-out corridor for the spine and the bus head ports.** Power, mines, coal taps and malls can't build there.
   Head ports must stay reachable by belt and on foot.
4. **A free-form factory must actually stand free-form.** An overseer override never merges into a slot block.
   Building it includes direct links to named plate lines, in the same way as the red factories that lasted the whole
   run.
5. **Failures name their obstacle.** Every failed link, trunk or repair returns the blocking entity and its position,
   plus a concrete clearing step the deciders can order.
6. **Research never idles.** When the queue empties, queue the next roadmap technology; the deciders can still change it.
7. **Demand from reachable needs.** Count "ports want" only for ports a belt can reach, so the rules stop pushing
   outposts.
8. **Check every self-upgrade.**
   - Before and after, record every science rate and the entity count of each live site for 20 game minutes.
   - If any science rate falls by half, or a live site loses entities it shouldn't, roll back automatically.
   - Add a test with overlapping segment buses.

## The save

`m00830-stop-220111` holds three overlapping buses, an unreachable bus head and a broken live bus. Even with fixes 1–3,
it would take much hand repair to get running again. **A fresh world after fixes 1–4 is the better test.**
