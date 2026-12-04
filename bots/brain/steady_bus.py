"""The steady bus: a bus that only ever grows. Every line keeps its lane for the life of the world; a new factory is
a new tap on a standing line, a new item a new line on a free lane. Nothing that is laid moves.

Atlas's design_bus plans one bus for one set of ports, and relay keeps a line's lane only while its ports are exactly
the same: one more factory on the iron line freed the line to move. Measured over the fixture maps, each era change
took up 30 to 45% of the laid bus (era 3: 800 to 1,100 pieces gone, 200 to 400 turned), and the factories starved
while it was down.

    bus = grow(fp, stages, kit, old=None)

`stages` are the ports in the order they are built (era by era): a port is only ever fed by sources of its own stage
or an earlier one, so any first part of the plan works on its own (`needed` gives the pieces that part takes). Given
`old`, every line of it keeps its lane, direction and taps, and the new ports join.

Geometry is Atlas's (layout/bus.py): a split bus, taps by splitter, lines passing under each other's branches."""

from __future__ import annotations

import random
from collections import defaultdict
from dataclasses import replace

from atlas.design.model import VEC, E, opposite
from atlas.layout.bus import (SPLIT_BACK, TAIL, TRIES, Bus, Line, Terminal, _belt, _between, _frame, _in_frame, _pairs,
                              _sequence, _walk, along, locate, runs_of)
from atlas.plan.data import game

SEARCH = 32               # layouts tried before the cheapest clean one is taken
PAST = 8                  # a partly laid line runs this far past the last tap in use


def _g(t: Terminal) -> tuple[int, int]:
    return (t.run, t.pos)


def _tkey(t: Terminal) -> tuple:
    return (t.item, t.io, (int(t.tile[0]), int(t.tile[1])))


def _feeds(ln: Line) -> list[Terminal]:
    return [t for t in ln.terms if t.io in ("src", "xfer-in")]


def _takes(ln: Line) -> list[Terminal]:
    return [t for t in ln.terms if t.io in ("sink", "xfer-out")]


def _ahead(ln: Line, a: Terminal, b: Terminal) -> bool:
    """Is b downstream of a on this line?"""
    return _g(b) > _g(a) if ln.sign > 0 else _g(b) < _g(a)


class _Plan:
    """The lines, stage by stage (no geometry yet)."""

    def __init__(self, runs, lines, taken, rng, gap, users):
        self.users = users                             # {item: ports that will ever take it}
        self.runs, self.lines, self.taken, self.rng, self.gap = runs, lines, set(taken), rng, gap
        self.problems: list[str] = []
        self.late = 0                                  # users a joining source may come in behind (_join)

    def _new(self, item, half, sign, terms) -> Line:
        n = 1 + max((ln.n for ln in self.lines if ln.item == item), default=-1)
        ln = Line(item, half, sign, -1, terms, n=n)
        self.lines.append(ln)
        return ln

    def _room(self, ln: Line, t: Terminal) -> bool:
        """May the line run on to t? A standing line shares its lane only with lines clear of its new stretch."""
        if ln.lat < 0:
            return True
        lo, hi = replace(ln, terms=ln.terms + [t]).span_g(self.runs)
        return all(hi < a or b < lo for o in self.lines if o is not ln and o.lat == ln.lat
                   for a, b in [o.span_g(self.runs)])

    def add(self, item: str, terms: list[Terminal]) -> None:
        mine = [ln for ln in self.lines if ln.item == item]
        sinks = sorted((t for t in terms if t.io == "sink"), key=_g)
        for t in sorted((t for t in terms if t.io == "src"), key=_g):
            fit = [ln for ln in mine if ln.half == t.side and self._room(ln, t)]
            if fit:                                   # the line with the most users past it
                max(fit, key=lambda ln: sum(_ahead(ln, t, u) for u in _takes(ln) + sinks)).terms.append(t)
            else:
                back = bool(sinks) and all(_g(u) < _g(t) for u in sinks)      # its users all stand nearer the head
                mine.append(self._new(item, t.side, -1 if back else 1, [t]))
        pending: dict[int, list[Terminal]] = defaultdict(list)
        for h in (-1, 1):
            group = [t for t in sinks if t.side == h]
            for t in group:
                fit = [ln for ln in mine if ln.half == h and any(_ahead(ln, f, t) for f in _feeds(ln))
                       and self._room(ln, t)]
                if fit:
                    min(fit, key=lambda ln: min(abs(along(self.runs, *_g(f)) - along(self.runs, *_g(t)))
                                                for f in _feeds(ln) if _ahead(ln, f, t))).terms.append(t)
                else:
                    pending[h].append(t)
        for h, group in pending.items():
            if not any(t.io == "src" for ln in mine for t in ln.terms):
                self.problems += [f"{t.owner} needs {item} but nothing on the spine makes it" for t in group]
            elif not self._serve(item, h, group, mine):
                self.problems.append(f"{item}: no clear spot to feed the {'left' if h < 0 else 'right'} half's users "
                                     f"({', '.join(t.owner for t in group)[:120]})")
        for ln in list(mine):
            for t in [t for t in ln.terms if t.io == "src" and not any(_ahead(ln, t, u) for u in _takes(ln))]:
                self._join(item, ln, t, mine)

    def _join(self, item, ln: Line, t: Terminal, mine) -> None:
        """A source with no user past it on its own half's lines goes across into a line that has some, by a short line
        of its own. Stream 1204: the second circuit factory stood past every user on its half, so its output went
        nowhere, and blue science starved for circuits beside a full factory."""
        spots = []
        for o in mine:
            for dirn, g in [(d, g) for d in (1, -1) for g in _walk(self.runs, t, d)] if o is not ln and _feeds(o) else ():
                past = sum((g < _g(u)) if o.sign > 0 else (_g(u) < g) for u in _takes(o))
                if past and any((_g(f) < g) if o.sign > 0 else (g < _g(f)) for f in _feeds(o)) and all(
                        (g[0], g[1] + j) not in self.taken for j in range(-self.gap, self.gap + 1)):
                    spots.append((-past, abs(along(self.runs, *g) - along(self.runs, *_g(t))), dirn, g, o))
        if not spots:
            return
        spots.sort(key=lambda s: s[:2])
        spots = [s for s in spots if s[0] <= spots[0][0] + self.late]      # where the most users are still to come
        *_, dirn, at, o = self.rng.choice(spots[:40]) if self.rng else spots[0]
        ln.terms.remove(t)
        if not ln.terms:
            self.lines.remove(ln)
            mine.remove(ln)
        new = self._new(item, t.side, dirn, [t])
        mine.append(new)
        new.terms.append(Terminal(item, "xfer-out", t.tile, owner=f"transfer:{item}", run=at[0], pos=at[1], side=0,
                                  peer=o.key))
        o.terms.append(Terminal(item, "xfer-in", t.tile, owner=f"transfer:{item}", run=at[0], pos=at[1], side=0))
        self.taken.add(at)

    def _serve(self, item, h, group, mine) -> bool:
        """New lines for these users, each started by a transfer off a line that has a source."""
        feeders = [ln for ln in mine if any(t.io == "src" for t in ln.terms)]
        n = len(group)
        # a line that starts out flowing back serves no one further out, where the later eras' blocks go: last choice,
        # unless these are all its users (a science pack's: the labs)
        backs = (True,) if n == self.users.get(item) else (False, True)
        for back, k in [(b, k) for b in backs for k in (0, n, *range(1, n))]:
            plan, trial = [], set(self.taken)
            for part, sign in ((group[:k], -1), (group[k:], 1)):
                if not part:
                    continue
                spot = self._spot(feeders, part, sign, trial, back)
                if spot is None:
                    break
                plan.append((part, sign, spot))
                trial.add(spot[1])
            else:
                for part, sign, (feeder, at, dirn) in plan:
                    if feeder.lat < 0:
                        feeder.sign = dirn
                    twin = self._new(item, h, sign, list(part))
                    mine.append(twin)
                    twin.terms.append(Terminal(item, "xfer-in", part[0].tile, owner=f"transfer:{item}", run=at[0],
                                               pos=at[1], side=0))
                    feeder.terms.append(Terminal(item, "xfer-out", part[0].tile, owner=f"transfer:{item}", run=at[0],
                                                 pos=at[1], side=0, peer=twin.key))
                    self.taken.add(at)
                return True
        return False

    def _spot(self, feeders, part, sign, taken, back):
        """(feeder, (run, pos), flow) where a transfer may leave: downstream of the feeder's first source, before the
        part's first user (after its last one for a line that flows back), `gap` tiles from every port."""
        first, last = _g(part[0]), _g(part[-1])
        best = None
        for f in feeders:
            src = [t for t in f.terms if t.io == "src"]
            idle = f.lat < 0 and not _takes(f)
            for dirn in ((1, -1)[:1 + back] if idle else (f.sign,)):
                at = (min if dirn > 0 else max)(src, key=_g)
                ok = []
                for g in _walk(self.runs, at, dirn):
                    if (g >= (first[0], first[1] - 1)) if sign > 0 else (g <= (last[0], last[1] + 1)):
                        continue
                    if all((g[0], g[1] + j) not in taken for j in range(-self.gap, self.gap + 1)):
                        ok.append(g)
                if not ok:
                    continue
                goal = along(self.runs, *(first if sign > 0 else last))
                ok.sort(key=lambda g: abs(along(self.runs, *g) - goal) + abs(along(self.runs, *g) - along(
                    self.runs, *_g(at))))
                g = self.rng.choice(ok[:12]) if self.rng else ok[0]
                dist = abs(along(self.runs, *g) - goal)
                if best is None or dist < best[0]:
                    best = (dist, f, g, dirn)
        return best[1:] if best else None


def _lanes(bus: Bus, W: int, rng) -> None:
    """A lane for every new line; a standing one keeps its own. A lane nobody uses comes first: a line that shares
    one could not run on past the other."""
    mid = W // 2
    pools = {-1: list(range(1, mid)), 1: list(range(mid, W - 1))}
    taken: dict[int, list[tuple]] = defaultdict(list)
    for ln in bus.lines.values():
        if ln.lat >= 0:
            taken[ln.lat].append(ln.span_g(bus.runs))
    new = sorted((ln for ln in bus.lines.values() if ln.lat < 0), key=lambda ln: ln.span_g(bus.runs)[0])
    if rng:
        rng.shuffle(new)
    for ln in new:
        lo, hi = ln.span_g(bus.runs)
        prefs = sorted(pools[ln.half], key=lambda i: (bool(taken[i]), rng.random() if rng else 0.0, -abs(i - mid)))
        lat = next((i for i in prefs if all(hi < a or b < lo for a, b in taken[i])), None)
        if lat is None:
            bus.problems.append(f"no lane left in the {'left' if ln.half < 0 else 'right'} half for {ln.item}")
            continue
        ln.lat = lat
        taken[lat].append((lo, hi))


def _lay(bus: Bus, kit, W: int, gd, old_poles) -> None:
    """Every piece of the bus (Atlas's _lay), each one tagged with what it is for (`bus.tags`), and no line dives
    under a tile where something joins it."""
    ents: list[E] = []
    occupied: dict = {}
    dips: set = set()
    own: dict[str, set] = defaultdict(set)            # a line's own splitters
    joins: dict[str, set] = defaultdict(set)          # ... and the tiles where a source or a transfer comes in
    tags = bus.__dict__["tags"] = {}

    def put(e: E, tag) -> None:
        for t in e.tiles:
            if t in occupied:
                bus.problems.append(f"bus clash at {t}: {occupied[t]} and {e.kind} {e.name}")
            occupied[t] = f"{e.kind} {e.name}"
        tags[min(e.tiles)] = tag
        ents.append(e)

    lines = [ln for ln in bus.lines.values() if ln.lat >= 0]
    frames = {ln.key: _frame(bus, ln) for ln in lines}
    flat = {ln.key: (ln.lat if ln.sign > 0 else W - 1 - ln.lat) for ln in lines}
    for ln in lines:
        R, lat = frames[ln.key], flat[ln.key]
        for t in ln.terms:
            k, pos, side = _in_frame(bus, ln, t, W)
            r = R[k]
            sdir = r.side_dir(side)
            edge = 0 if side < 0 else W - 1
            tag = ("branch", ln.key, _tkey(t) if t.io != "xfer-out" else ("xfer", t.peer))
            if t.io == "xfer-out":
                twin = bus.lines.get(t.peer)
                if twin is None or twin.lat < 0:
                    bus.problems.append(f"{ln.item}: transfer to a line that has no lane")
                    continue
                tl_f = twin.lat if ln.sign > 0 else W - 1 - twin.lat
                side = 1 if tl_f > lat else -1
                sdir = r.side_dir(side)
            if t.io in ("sink", "xfer-out"):
                s, nb = pos - SPLIT_BACK, lat + side
                a, b = r.tile(s, lat), r.tile(s, nb)
                across = r.heading in ("north", "south")
                put(E("splitter", min(a[0], b[0]), min(a[1], b[1]), 2 if across else 1, 1 if across else 2, r.heading,
                      "splitter"), ("line", ln.key, a))
                own[ln.key].add(a)
                dips.add(b)
                for la in _between(nb, edge if t.io == "sink" else tl_f - side):
                    put(_belt(kit, r.tile(pos, la), sdir), tag)
                    dips.add(r.tile(pos, la))
            elif t.io == "src":
                joins[ln.key].add(r.tile(pos, lat))
                for la in _between(edge, lat + side):
                    put(_belt(kit, r.tile(pos, la), opposite(sdir)), tag)
                    dips.add(r.tile(pos, la))
                if t.owner.startswith("corridor:"):
                    bus.seeds[r.tile(pos, edge)] = {"left": t.item, "right": t.item}
            else:
                joins[ln.key].add(r.tile(pos, lat))
    reach = gd.ug_reach(kit.underground)
    paths = bus.__dict__["paths"] = {}
    for ln in lines:
        R, lat = frames[ln.key], flat[ln.key]
        path = paths[ln.key] = []                     # (tile, underground partner) in flow order
        keep = own[ln.key] | joins[ln.key]
        for n_part, (run_k, part) in enumerate(_sequence(bus, ln, R, lat, W, dips)):
            need = [i for i, (t, _) in enumerate(part) if t in dips and t not in own[ln.key]]
            fixed = {i for i, (t, _) in enumerate(part) if t in keep}
            pairs, err = _pairs(need, 1 if n_part == 0 else 0, len(part) - 1, reach, fixed)
            if err:
                bus.problems.append(f"{ln.item} line, run {run_k}: {err}")
            under = {i for a, b in pairs for i in range(a + 1, b)}
            mate = {a: b for a, b in pairs} | {b: a for a, b in pairs}
            ins = {a for a, _ in pairs}
            for i, (t, facing) in enumerate(part):
                if i in under:
                    if t in joins[ln.key]:
                        bus.problems.append(f"{ln.item} line: under ground at {t}, where its source comes in")
                    continue
                path.append((t, part[mate[i]][0] if i in mate else None))
                if t in own[ln.key]:
                    if i in mate:
                        bus.problems.append(f"{ln.item} line: its splitter at {t} is on an underground end")
                    continue
                kind = "belt" if i not in mate else "ug-in" if i in ins else "ug-out"
                put(E(kit.underground if kind != "belt" else kit.belt, t[0], t[1], 1, 1,
                      R[run_k].heading if kind != "belt" else facing, kind), ("line", ln.key, t))
    _poles(bus, kit, W, gd, put, occupied, old_poles)
    bus.entities = ents
    at = {t: (e, tags[min(e.tiles)]) for e in ents if e.kind != "pole" for t in e.tiles}
    for t, (e, tag) in at.items():                     # nothing may run into another item's belt
        if e.kind == "ug-in":
            continue
        hit = at.get((t[0] + VEC[e.dir][0], t[1] + VEC[e.dir][1]))
        if hit and hit[0].dir != opposite(e.dir) and bus.lines[hit[1][1]].item != bus.lines[tag[1]].item:
            bus.problems.append(f"{bus.lines[tag[1]].item} runs into {bus.lines[hit[1][1]].item} at {t}")


def _poles(bus: Bus, kit, W: int, gd, put, occupied: dict, old) -> None:
    """Poles along both edges and a row across; a standing pole stays, and only a gap in the wire gets a new one."""
    _, wire = gd.pole(kit.pole)
    gap = max(2, int(wire) - 1)
    stood = {e.tile for e in old or ()}
    for e in old or ():
        if e.tile not in occupied:
            put(e, ("pole",))
    for r in bus.runs:
        lo, hi = r.span()
        for edge in (0, W - 1):
            last = None
            for p in range(lo, hi + 1):
                t = r.tile(p, edge)
                if t in occupied:
                    if t in stood and occupied[t].startswith("pole"):
                        last = p
                    continue
                # a standing pole just ahead closes the gap: no new one before it
                near = next((q for q in range(p + 1, min(hi, (last if last is not None else p) + int(wire)) + 1)
                             if r.tile(q, edge) in stood and occupied.get(r.tile(q, edge), "").startswith("pole")), None)
                if (last is None or p - last >= gap) and near is None:
                    put(E(kit.pole, t[0], t[1], kind="pole"), ("pole",))
                    last = p
    for r in bus.runs:
        lo, hi = r.span()
        for p in range(lo, hi + 1):
            row = [r.tile(p, lat) for lat in range(1, W - 1)]
            if all(t not in occupied or occupied[t].startswith("pole") for t in row):
                lat = 0
                while lat < W - 1:
                    lat = min(W - 1, lat + gap)
                    t = r.tile(p, lat)
                    if t not in occupied:
                        put(E(kit.pole, t[0], t[1], kind="pole"), ("pole",))
                return
    bus.problems.append("no free crossing for poles between the spine's two edges")


def _ekey(e: E) -> tuple:
    return (e.kind, e.name, e.x, e.y, e.w, e.h, e.dir)


def moved(old: Bus, new: Bus) -> int:
    """Pieces of the old bus the new one does not have as they stand."""
    have = {_ekey(e) for e in new.entities}
    return sum(_ekey(e) not in have for e in old.entities)


def grow(fp, stages: list[list[Terminal]], kit, old: Bus | None = None, tries: int = TRIES) -> Bus:
    """The bus for these ports, stage by stage, on top of `old` (its lines keep lane, direction and taps)."""
    gd = game()
    spine = fp.corridors["spine"]
    W, runs = spine.width, runs_of(spine)
    base: list[str] = []
    have = {_tkey(t) for ln in (old.lines.values() if old else ()) for t in ln.terms if t.io in ("src", "sink")}
    todo: list[dict[str, list[Terminal]]] = []
    busy = {_g(t) for ln in (old.lines.values() if old else ()) for t in ln.terms}
    for terms in stages:
        by: dict[str, list[Terminal]] = defaultdict(list)
        for t in terms:
            if _tkey(t) in have:
                continue
            loc = locate(runs, t.tile, W)
            if loc is None:
                base.append(f"{t.owner} {t.item} at {t.tile}: not on a straight stretch of the spine's edge")
                continue
            have.add(_tkey(t))
            t.run, t.pos, t.side = loc
            busy.add(_g(t))
            by[t.item].append(t)
        todo.append(by)
    if old is not None and "tags" in old.__dict__ and not any(todo) and not base:
        return old                                    # no new port: the bus as it stands
    best, score, early = None, None, {t.owner for t in stages[0]}
    users: dict[str, int] = defaultdict(int)
    for item, io, _ in {_tkey(t) for terms in stages for t in terms} | have:
        users[item] += io == "sink"
    poles = [e for e in old.entities if e.kind == "pole"] if old else []
    for attempt in range(tries):
        rng = random.Random(attempt) if attempt else None
        kept = [replace(ln, terms=list(ln.terms)) for ln in old.lines.values()] if old else []
        plan = _Plan(runs, kept, busy, rng, (2, 1, 2, 1, 2, 1, 3, 4)[attempt % 8], users)
        plan.late = attempt // 10
        for by in todo:
            for item, ts in by.items():
                plan.add(item, ts)
        bus = Bus(runs, problems=base + plan.problems)
        for ln in plan.lines:                         # a line nobody draws on is not laid; nor a source past its users
            if not _takes(ln):
                continue
            ln.terms = [t for t in ln.terms if t.io != "src" or any(_ahead(ln, t, u) for u in _takes(ln))]
            bus.lines[ln.key] = ln
        _lanes(bus, W, rng)
        _lay(bus, kit, W, gd, poles)
        s = (len(bus.problems),)
        if s[0] <= len(base):                          # clean: what it moves, then what the first stage costs to lay
            s += (moved(old, bus) if old else 0, len(needed(bus, early)))
        if score is None or s < score:
            best, score = bus, s
        if len(score) > 1 and attempt >= SEARCH:
            break
    return best


def needed(bus: Bus, owners) -> set:
    """The tiles of the belts, undergrounds and splitters the blocks in `owners` use ("<key>@<slot>", "head:<item>",
    "corridor:..."): each line from the first source in use to PAST tiles beyond the last tap in use, and only the
    branches of ports in use. A bus laid for some blocks is a part of the bus laid for more of them."""
    owners = set(owners)
    made = {t.item for ln in bus.lines.values() for t in ln.terms if t.io == "src" and t.owner in owners}

    def on(t) -> bool:                                # (the labs' lane for a pack nothing makes yet: not laid)
        return t.owner in owners and t.item in made

    live: set[str] = set()
    grew = True
    while grew:                                       # a line is used by its own taps and by the lines it feeds
        grew = False
        for key, ln in bus.lines.items():
            if key not in live and any((t.io == "sink" and on(t)) or (t.io == "xfer-out" and t.peer in live)
                                       for t in ln.terms) and any(
                    t.io == "xfer-in" or (t.io == "src" and on(t)) for t in ln.terms):     # (a join waits for its source)
                live.add(key)
                grew = True
    out: set = set()
    W = bus.runs[0].w
    tags, paths = bus.__dict__["tags"], bus.__dict__["paths"]
    for key in live:
        ln = bus.lines[key]
        R = _frame(bus, ln)
        flat = ln.lat if ln.sign > 0 else W - 1 - ln.lat
        path = paths[key]
        at = {t: i for i, (t, _) in enumerate(path)}

        def where(t) -> int | None:
            k, pos, _ = _in_frame(bus, ln, t, W)
            return at.get(R[k].tile(pos - (SPLIT_BACK if t.io in ("sink", "xfer-out") else 0), flat))

        feeds = [where(t) for t in ln.terms if (t.io == "src" and on(t)) or t.io == "xfer-in"]
        taps = [where(t) for t in ln.terms if (t.io == "sink" and on(t)) or (t.io == "xfer-out" and t.peer in live)]
        feeds, taps = [i for i in feeds if i is not None], [i for i in taps if i is not None]
        if not taps:
            continue
        lo, hi = min(feeds, default=0), min(len(path) - 1, max(taps) + PAST)
        for t, mate in path[lo:hi + 1]:
            out.add(t)
            if mate is not None:
                out.add(mate)
    for t, tag in tags.items():
        if tag[0] == "branch" and tag[1] in live:
            ref = tag[2]
            if ref[0] == "xfer":
                if ref[1] in live:
                    out.add(t)
            elif any(_tkey(u) == ref and on(u) for u in bus.lines[tag[1]].terms):
                out.add(t)
    # a splitter counts by either of its tiles
    for e in bus.entities:
        if e.kind == "splitter" and not out.isdisjoint(e.tiles):
            out |= set(e.tiles)
    return out
