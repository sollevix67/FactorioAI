"""Buildings a site was meant to have and does not: the game refused their tile, or a belt line has a hole.

Run 20261122-133537: a gear factory's build placed 32 buildings and three belts were refused (a tree the map did
not know stood beside the port). Two of them were the factory's first belts behind its iron port, the third one
sat in the middle of its plate line. The belt from the iron mine ended one tile short of the factory, filled up and
backed up into the mine; the factory never made a gear. The build only wrote "3 failed" into the site's note, so
nobody looked again, and the planners read the starving factory as a plate shortage (another mine, an outpost, a
second gear factory) for the rest of the run.

    record(site, gaps)     a build's refused buildings, kept on the site (params["gaps"]): what, where, which way
    audit(crew)            every AUDIT_EVERY_MIN: for each starving site with belts, one look at its belts. A belt
                           that runs out onto an empty tile, with an unfed belt of the same site a few free tiles
                           on, is a hole: the belts that close it become gaps. It finds holes from any cause (and
                           in sites built before gaps were recorded)
    alerts(crew)           an urgent "gap-<site>" alert per site with gaps, fixed by {"do": "repair", "site"}; gaps
                           that failed MAX_TRIES repairs say so (rebuild the site elsewhere)
    repair(crew, site)     place them (Crew.repair calls it, with the pipe gaps of workshops), PASS at a time: a pass
                           that places nothing ends it. It never takes up a piece another site owns
    dormant(crew, site)    a bus of a segment that is not live: its gaps wait (no alert, no repair)
"""

from __future__ import annotations

import math
from collections import deque

from .world import BuildError

AUDIT_EVERY_MIN = 5.0         # game minutes between audits
SITE_EVERY_MIN = 15.0         # one site is looked at again after this long at the earliest
MAX_BRIDGE = 4                # belts a hole may need: farther than that it is no hole but two separate lines
MAX_TRIES = 2                 # repairs a gap gets; after that the tile counts as blocked for good
PASS = 10                     # gaps one repair pass tries (nearest first): a pass that places none ends the repair
STARVING_SHARE = 0.5          # a site with at least this share of its machines waiting for input gets audited
WAITING = ("waiting_for_source_items", "item_ingredient_shortage", "waiting_for_ingredients", "no_ingredients")
VEC = {"north": (0, -1), "east": (1, 0), "south": (0, 1), "west": (-1, 0)}
INSERTERS = ("burner-inserter", "inserter", "long-handed-inserter", "fast-inserter", "filter-inserter",
             "stack-inserter", "stack-filter-inserter", "bulk-inserter")
Tile = tuple[int, int]


def _tile(p) -> Tile:
    return math.floor(p[0]), math.floor(p[1])


def _key(g: dict) -> tuple:
    return g["name"], round(float(g["x"]), 1), round(float(g["y"]), 1)


# ------------------------------------------------------------------ recording
def record(site, gaps: list[dict], why: str = "") -> int:
    """Keep these refused buildings on the site (each once). Returns how many are new."""
    have = site.params.setdefault("gaps", [])
    known = {_key(g) for g in have}
    new = 0
    for g in gaps:
        g = dict(g)
        g.setdefault("tries", 0)
        if why and not g.get("why"):
            g["why"] = why
        if _key(g) not in known:
            have.append(g)
            known.add(_key(g))
            new += 1
    if not have:
        site.params.pop("gaps", None)
    return new


def pending(site) -> list[dict]:
    return [g for g in site.params.get("gaps") or [] if g.get("tries", 0) < MAX_TRIES]


def stuck(site) -> list[dict]:
    return [g for g in site.params.get("gaps") or [] if g.get("tries", 0) >= MAX_TRIES]


def _live(crew) -> list:
    z = getattr(crew, "zones", None)
    return list(z.live()) if z is not None and hasattr(z, "live") else []


def dormant(crew, site) -> bool:
    """A floorplan bus of a segment that is not live: its gaps wait for the segment to open (no alert, no repair).
    Run 20261201-132334: segment 3's planned bus was refused where segment 1's live bus stood; the repair of those
    2249 "gaps" took up 45 working pieces of the live bus and green science fell from 33/min to 0."""
    return site.kind == "bus" and site.params.get("segment") not in _live(crew)


def _owned_elsewhere(crew, site, x: float, y: float) -> bool:
    """Does another site own what stands on this tile (in its entities, or on a live bus's record of what it
    placed)? Such a piece works for that site: no repair of this one takes it up."""
    t, live = _tile((x, y)), _live(crew)
    for s in crew.base.sites:
        if s is site:
            continue
        if any(_tile((e[1], e[2])) == t for e in s.entities):
            return True
        if s.kind == "bus" and s.params.get("segment") in live \
                and any(_tile((k[1], k[2])) == t for k in s.params.get("placed") or []):
            return True
    return False


# ------------------------------------------------------------------ the belt-hole audit
def _starving(site) -> bool:
    total = sum((site.health or {}).values())
    return total > 0 and sum(site.health.get(k, 0) for k in WAITING) >= STARVING_SHARE * total


def _site_belts(site) -> list[tuple[Tile, str]]:
    return [(_tile((x, y)), d) for name, x, y, d in site.entities if name == "transport-belt"]


def _feed_ends(site) -> list[Tile]:
    """The last belt of each link that runs straight into the site (a feed port): it belongs to the link, but a
    hole right behind it starves the site just the same."""
    return [tuple(pt["end"]) for pt in site.params.get("ports", []) if pt.get("feed") and pt.get("fed")
            and pt.get("end")]


LOOK_RADIUS = 44              # one look's radius: inside the level's observe radius (freeplay-open: 48)


def _windows(tiles: list[Tile], r: int = LOOK_RADIUS) -> list[tuple[float, float, int, list[Tile]]]:
    """Tiles split into square windows that one look each covers: (x, y, radius, tiles), nearest-first order is the
    caller's. A long bus line is many windows (run 20261201-132334: one look at the gear line was refused as "too
    big", every audit gave up, and a hole cut red science off for 170 minutes). A look is a circle: the window's corners lie
    inside it (corner poles were called missing for good)."""
    side = int((r - 2) * math.sqrt(2))
    cells: dict[tuple[int, int], list[Tile]] = {}
    for t in tiles:
        cells.setdefault((math.floor(t[0] / side), math.floor(t[1] / side)), []).append(t)
    out = []
    for ts in cells.values():
        xs, ys = [t[0] for t in ts], [t[1] for t in ts]
        cx, cy = (min(xs) + max(xs)) / 2 + 0.5, (min(ys) + max(ys)) / 2 + 0.5
        out.append((cx, cy, math.ceil(math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2) + 1, ts))
    return out


def look_tiles(crew, tiles: list[Tile], walk: bool = False) -> tuple[list[dict], set[Tile]]:
    """Every entity on these tiles, however far apart they are: one look per window. A window out of the level's
    observe range is walked to when `walk`, else left out. Returns (entities, the tiles that were looked at)."""
    w = crew.w
    ents: dict[tuple, dict] = {}
    seen: set[Tile] = set()
    rng = max(0.0, float(getattr(w, "observe_range", 60)) - 2)
    wins = _windows(list(dict.fromkeys(tiles)))
    pos = getattr(w, "pos", None)
    far = (lambda c: math.dist(c, pos)) if pos is not None else (lambda c: 0.0)
    for cx, cy, rad, ts in sorted(wins, key=lambda v: far((v[0], v[1]))):
        if far((cx, cy)) > rng:
            if not walk:
                continue
            w.near(cx, cy, dist=8)
        d = w.observe(rad, x=cx, y=cy, include=["entities", "obstacles"], belts=True)
        for e in d.get("entities") or []:
            ents[(e.get("name"), e.get("x"), e.get("y"))] = e
        seen.update(ts)
    return list(ents.values()), seen


def _look(crew, tiles: list[Tile]) -> list[dict]:
    """Every entity on these tiles (all of them looked at, or BuildError)."""
    ents, seen = look_tiles(crew, tiles)
    if len(seen) < len(set(tiles)):
        raise BuildError("part of the site is out of observe range from here")
    return ents


def stands(entities: list[dict], name: str, x: float, y: float, direction: str | None = None,
           belt_type: str | None = None) -> bool:
    """Is this very building on the ground (same name and position; same direction and underground type when
    given)?"""
    for e in entities:
        if e.get("name") != name or abs(float(e.get("x", 1e9)) - x) > 0.26 or abs(float(e.get("y", 1e9)) - y) > 0.26:
            continue
        if direction and name not in ("small-electric-pole", "medium-electric-pole", "big-electric-pole",
                                      "substation", "iron-chest", "wooden-chest", "steel-chest")                 and e.get("direction") and e.get("direction") != direction:
            continue
        if belt_type and e.get("belt_type") and e.get("belt_type") != belt_type:
            continue
        return True
    return False


def holes(w, site, entities: list[dict]) -> list[dict]:
    """Belts that close the holes in a site's belt lines, from one look at it (entities with belt detail).

    A dead end: a belt of the site (or the last belt of a link into one of its feed ports) whose next tile holds
    nothing at all. An orphan: a belt of the site that nothing feeds, no other belt and no inserter (an
    underground's exit does not count: its entrance feeds it). A dead end with an orphan at most MAX_BRIDGE free
    tiles on is one line with a hole: the belts along the shortest way close it, entering the orphan from behind
    or from the side (never head-on). Each dead end and each orphan closes one hole at most."""
    own = {t for t, _ in _site_belts(site)}
    occupied: set[Tile] = set()
    belts: dict[Tile, dict] = {}
    drops: set[Tile] = set()
    for e in entities:
        try:
            occupied |= w.footprint(e["name"], e["x"], e["y"], e.get("direction", "north"))
        except Exception:  # noqa: BLE001 - an entity the catalog does not size: its own tile at least
            occupied.add(_tile((e["x"], e["y"])))
        if e["name"].endswith("transport-belt"):                    # any tier
            belts[_tile((e["x"], e["y"]))] = e
        if e["name"] in INSERTERS and e.get("drop"):
            drops.add(_tile(e["drop"]))
    blocked = set(getattr(w, "water", ()) or ()) | set(getattr(w, "cliffs", ()) or ())

    def ahead(t: Tile, d: str) -> Tile:
        return t[0] + VEC[d][0], t[1] + VEC[d][1]

    ends = []
    for t in sorted(own | set(_feed_ends(site))):
        e = belts.get(t)
        if e is None or e.get("feeds"):
            continue
        a = ahead(t, e.get("direction", "north"))
        if a not in occupied and a not in blocked:
            ends.append((t, a))
    unders = {_tile((e["x"], e["y"])): e for e in entities if e["name"].endswith("underground-belt")}

    def downstream(start: Tile, limit: int = 600) -> set[Tile]:
        """Every belt tile items from `start` pass (through undergrounds too)."""
        out, t = set(), start
        while t not in out and len(out) < limit:
            out.add(t)
            e = belts.get(t) or unders.get(t)
            if e is None:
                break
            if e["name"].endswith("underground-belt") and e.get("belt_type") == "input" and e.get("pairs_with"):
                t = _tile(e["pairs_with"])
                continue
            t = ahead(t, e.get("direction", "north"))
        return out

    # an orphan is the first belt of a line nothing feeds yet. A belt whose own line passes an inserter's drop tile
    # is fed already: it is the tail of an output line (the belts behind where machines put their items). Run
    # 20261127-101219 site 22: the cable line's first two belts sat behind the cable inserters' drops, the audit read
    # them as orphans and bridged the iron line's dead end into them; iron filled the cable lane and green science
    # stopped for 150 game minutes
    orphans = {}
    for t in own:
        e = belts.get(t)
        if e is not None and not e.get("fed_by") and t not in drops and not (downstream(t) & drops):
            orphans[t] = e.get("direction", "north")
    if not ends or not orphans:
        return []
    # a port's tiles are where its link arrives: no bridge runs over them, and the belt right behind a port (which
    # waits for that link when the port is not fed yet) is joined only by the link's own last belt. Otherwise a
    # dead end nearby would run its items into another input (gears onto a factory's circuit line)
    ports = [(tuple(pt["end"]), tuple(pt["approach"])) for pt in site.params.get("ports", [])
             if pt.get("end") and pt.get("approach")]
    reserved = {t for p in ports for t in p}

    def port_of(t: Tile):
        return next((e for e, _ in ports if abs(e[0] - t[0]) + abs(e[1] - t[1]) == 1), None)

    # a free tile another belt already points into would take that belt's items too: never part of a bridge
    into: dict[Tile, set[Tile]] = {}
    for t, e in belts.items():
        into.setdefault(ahead(t, e.get("direction", "north")), set()).add(t)
    pointed = set(into)

    def bridge(end: Tile, first: Tile):
        """Shortest way from the dead end's next tile to a tile beside an orphan, entering it legally."""
        if into.get(first, set()) - {end} or first in reserved:
            return None
        q = deque([(first, [first])])
        seen = {first}
        while q:
            t, path = q.popleft()
            for d, (dx, dy) in VEC.items():
                n = (t[0] + dx, t[1] + dy)
                if n in orphans and n != end and ahead(n, orphans[n]) != t \
                        and port_of(n) in (None, end):             # not into its front, not another port's
                    return n, path
            if len(path) >= MAX_BRIDGE:
                continue
            for dx, dy in VEC.values():
                n = (t[0] + dx, t[1] + dy)
                if n in seen or n in occupied or n in blocked or n in pointed or n in reserved:
                    continue
                seen.add(n)
                q.append((n, path + [n]))
        return None

    def carried(tiles) -> set[str]:
        out: set[str] = set()
        for t in tiles:
            lanes = (belts.get(t) or unders.get(t) or {}).get("lanes") or []
            for lane in (lanes.values() if isinstance(lanes, dict) else lanes):
                if isinstance(lane, dict):
                    out |= {k for k, v in lane.items() if v}
        return out

    found = []
    for end, first in ends:
        b = bridge(end, first)
        if b is not None and end in downstream(b[0]):
            continue                     # its own start: closing it would make a loop, not a line
        if b is not None:
            mine, theirs = carried([end]), carried(downstream(b[0]))
            if mine and theirs and not (mine & theirs):
                continue                 # two lines that carry different items are two lines, not one with a hole
        if b is not None:
            found.append((len(b[1]), end, b[0], b[1]))
    out, used_ends, used_orphans, used_tiles = [], set(), set(), set()
    for _, end, orphan, path in sorted(found):
        if end in used_ends or orphan in used_orphans or used_tiles & set(path):
            continue
        used_ends.add(end)
        used_orphans.add(orphan)
        used_tiles |= set(path)
        for i, t in enumerate(path):
            nxt = path[i + 1] if i + 1 < len(path) else orphan
            d = next(k for k, v in VEC.items() if v == (nxt[0] - t[0], nxt[1] - t[1]))
            out.append({"name": "transport-belt", "x": t[0] + 0.5, "y": t[1] + 0.5, "dir": d, "tries": 0,
                        "why": f"a hole in its belt line: the belt at {end} runs out {len(path)} tile(s) short of "
                               f"the belt at {orphan}"})
    return out


def audit(crew, force: bool = False) -> list[str]:
    """Look for belt holes in starving sites (throttled). Returns a note per site where holes were found."""
    now = crew._minute()
    if not force and now - crew.__dict__.get("_gap_audit_at", -1e9) < AUDIT_EVERY_MIN:
        return []
    crew._gap_audit_at = now
    seen_at = crew.__dict__.setdefault("_gap_site_at", {})
    notes = []
    for site in list(crew.base.sites):
        if not _site_belts(site) or not _starving(site) or pending(site):
            continue
        if site.params.get("segment_block"):
            continue                     # a floorplan slot's belts are its design's: a hole there is a refused tile,
            #                              recorded at build time, never a guess (a guess joined iron into cable)
        if not force and now - seen_at.get(site.id, -1e9) < SITE_EVERY_MIN:
            continue
        tiles = [t for t, _ in _site_belts(site)] + _feed_ends(site)
        try:
            found = holes(crew.w, site, _look(crew, tiles))
        except Exception:  # noqa: BLE001 - out of observe range, a stub world: no verdict, again next audit
            continue
        seen_at[site.id] = now
        n = record(site, found)
        if n:
            notes.append(f"site {site.id}: {n} belt(s) missing in its belt lines (first at "
                         f"({found[0]['x']}, {found[0]['y']}))")
    return notes


# ------------------------------------------------------------------ alerts and repair
def alerts(crew) -> list[dict]:
    out = []
    for site in crew.base.sites:
        if dormant(crew, site):
            continue
        todo, given_up = pending(site), stuck(site)
        if todo:
            first = todo[0]
            names = sorted({g["name"] for g in todo})
            out.append({"level": "urgent", "key": f"gap-{site.id}",
                        "what": f"site {site.id} ({site.kind}{' ' + str(site.params.get('item')) if site.params.get('item') else ''}): "
                                f"{len(todo)} of its buildings were never placed ({', '.join(names)}; first at "
                                f"({first['x']}, {first['y']}): {str(first.get('why', ''))[:90]}). A belt line with "
                                "a hole carries nothing past it: repair places them",
                        "fix": {"do": "repair", "site": site.id}})
        elif given_up:
            fix = None
            if site.kind == "factory" and site.params.get("item"):
                fix = {"do": "replace", "site": site.id,
                       "with": {"do": "build", "module": "factory", "item": site.params["item"],
                                "per_minute": float(site.params.get("per_minute") or 5)}}
            out.append({"level": "warn", "key": f"gap-stuck-{site.id}",
                        "what": f"site {site.id} ({site.kind}): {len(given_up)} of its buildings could not be placed "
                                f"after {MAX_TRIES} repairs (first: {given_up[0]['name']} at ({given_up[0]['x']}, "
                                f"{given_up[0]['y']})): the site stays broken; rebuild it elsewhere",
                        "fix": fix})
    return out


def _take_wrong(crew, site, name: str, x: float, y: float, d: str, belt_type: str | None) -> bool:
    """A bus piece's tile holds a belt or underground that is not the planned one (wrong way or type: a hand-placed
    stand-in, run 20261201-132334): take it up so the planned piece can go down. True when something was taken.
    Never a piece another site owns (same run, minute 436: the plain belts of the live bus under segment 3's planned
    undergrounds were taken up as "wrong")."""
    w = crew.w
    if _owned_elsewhere(crew, site, x, y):
        return False
    try:
        ents = w.observe(2, x=x, y=y, include=["entities"]).get("entities") or []
    except Exception:  # noqa: BLE001
        return False
    took = False
    for e in ents:
        if math.floor(float(e.get("x", 1e9))) != math.floor(x) or math.floor(float(e.get("y", 1e9))) != math.floor(y):
            continue
        if e.get("name") not in ("transport-belt", "underground-belt", "fast-transport-belt", "fast-underground-belt"):
            return False                     # something else stands there: not ours to move
        if stands([e], name, x, y, d, belt_type):
            return False
        took = w.pickup(e["name"], float(e["x"]), float(e["y"]), e.get("direction") or "north") or took
    return took


def _drop_standing(crew, site, todo: list[dict]) -> list[dict]:
    """A bus site's gaps whose very piece is on the ground already come off the list (and onto its record of what
    stands); the rest are returned. Run 20261201-132334: a new segment's bus lay found its pieces standing from the
    old segment's bus, called 2249 of them holes, and the repair would have tried each one."""
    try:
        ents, seen = look_tiles(crew, [_tile((float(g["x"]), float(g["y"]))) for g in todo], walk=True)
    except Exception:  # noqa: BLE001 - no look: every gap is tried
        return todo
    keep = []
    for g in todo:
        x, y = float(g["x"]), float(g["y"])
        if _tile((x, y)) in seen and not g.get("placed") and stands(ents, g["name"], x, y, g.get("dir"), g.get("type")):
            site.params["gaps"].remove(g)
            k = [g["name"], round(x * 2) / 2, round(y * 2) / 2]
            if k not in site.params.setdefault("placed", []):
                site.params["placed"].append(k)
            continue
        keep.append(g)
    if not site.params.get("gaps"):
        site.params.pop("gaps", None)
    return keep


def repair(crew, site) -> tuple[int, list[str]]:
    """Place a site's pending gaps. Returns (placed, notes on what is still open)."""
    if dormant(crew, site):
        return 0, [f"segment {site.params.get('segment')}'s bus is not live: its gaps wait until it opens"]
    todo = pending(site)
    if not todo:
        return 0, []
    w = crew.w
    if site.kind == "bus":
        todo = _drop_standing(crew, site, todo)
        if not todo:
            return 0, []
    need: dict[str, int] = {}
    for g in todo:
        if not g.get("placed"):
            need[g["name"]] = need.get(g["name"], 0) + 1
    if need:
        crew.unlock_items(list(need))
        crew.make(need, extra=True)
    done, left, mark = 0, [], 0
    # the undergrounds this site has or plans: a repaired one may pair only with these
    ours = {(round(float(e[1]) * 2) / 2, round(float(e[2]) * 2) / 2) for e in site.entities if "underground" in e[0]}
    ours |= {(round(float(g["x"]) * 2) / 2, round(float(g["y"]) * 2) / 2) for g in site.params.get("gaps") or []
             if "underground" in g["name"]}
    ours |= {(k[1], k[2]) for k in site.params.get("placed") or [] if "underground" in str(k[0])}
    order = sorted(todo, key=lambda g: math.dist((g["x"], g["y"]), w.pos))
    for i, g in enumerate(order):
        if i % PASS == 0:
            # a pass placed nothing: stop (run 20261201-132334 walked 97 game minutes on 790 unplaceable pieces)
            if i and done == mark:
                left.append(f"{len(order) - i} not tried: a pass of {PASS} placed nothing")
                break
            mark = done
        name, x, y, d = g["name"], float(g["x"]), float(g["y"]), g.get("dir") or "north"
        try:
            if not g.get("placed"):
                if name == "underground-belt":
                    t = _tile((x, y))
                    w.clear([t])
                    w.near(x, y)
                    r = w.retry_blocked([t], lambda: w.run.place(name, x, y, d, g.get("type") or "input"))
                    if not r.get("ok") and site.kind == "bus" and _take_wrong(crew, site, name, x, y, d, g.get("type")):
                        r = w.run.place(name, x, y, d, g.get("type") or "input")
                    if not r.get("ok"):
                        raise BuildError(f"place {name} at ({x}, {y}): {r.get('code')} {r.get('message', '')}")
                    from .zones import ug_hijack           # never one that takes over another line's pair
                    why = ug_hijack(r, name, x, y, d, g.get("type") or "input", ours)
                    if why:
                        w.pickup(name, x, y, ((r.get("data") or {}).get("entity") or {}).get("direction") or d)
                        raise BuildError(f"place {name} at ({x}, {y}): {why}")
                    w.used.add(t)
                else:
                    try:
                        w.place(name, x, y, d, w.footprint(name, x, y, d))
                    except BuildError:
                        # a plain belt the wrong way on the bus's own tile (an old segment's piece kept on adoption):
                        # the game refuses the place ("rotate it instead"), so the wrong one comes up first.
                        # Eval red-d1de4b: red's copper tap stood west instead of north, and two repairs failed on it
                        if not (site.kind == "bus" and name.endswith("transport-belt")
                                and _take_wrong(crew, site, name, x, y, d, None)):
                            raise
                        w.place(name, x, y, d, w.footprint(name, x, y, d))
                site.entities.append((name, x, y, d))
                if site.kind == "bus":           # the bus's record of what stands: a later lay skips it
                    k = [name, round(x * 2) / 2, round(y * 2) / 2]
                    if k not in site.params.setdefault("placed", []):
                        site.params["placed"].append(k)
                if name.endswith("electric-pole") or name == "substation":
                    site.poles.append(_tile((x, y)))
                if g.get("fuel"):
                    w.fuel(x, y, int(g["fuel"]))
            if g.get("recipe") and not name.endswith("furnace"):   # a furnace sets its own (see workshop.build)
                r = w.act({"type": "set_recipe", "x": x, "y": y, "recipe": g["recipe"]})
                if not r.get("ok"):
                    g["placed"] = True             # standing: only its recipe is left to set
                    raise BuildError(f"set_recipe {g['recipe']} at ({x}, {y}): {r.get('code')}")
            site.params["gaps"].remove(g)
            done += 1
        except BuildError as exc:
            if site.kind == "bus" and "cannot_place" in str(exc) and not _drop_standing(crew, site, [g]):
                continue                           # refused because it stands already: no gap (walked up to by now)
            g["tries"] = g.get("tries", 0) + 1
            g["why"] = f"repair: {str(exc)[:110]}"
            left.append(f"{name} at ({x}, {y}): {str(exc)[:70]}")
    if not site.params.get("gaps"):
        site.params.pop("gaps", None)
    return done, left
