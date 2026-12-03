"""A new underground must never take over another line's underground pair (eval green-d1de4b, minute 227: a bus
exit placed between the old bus's iron pair took its entrance, the old exit stood orphaned, iron stopped there, and
red and green science died; at 228-232 eight more came out flipped onto the line feeding them)."""

from types import SimpleNamespace as NS

from brain import zones


def _r(**ent):
    return {"ok": True, "data": {"entity": {"name": "underground-belt", **ent}}}


def test_as_planned_or_paired_with_its_own_partner_is_fine():
    ours = {(63.5, 70.5), (63.5, 74.5)}
    assert zones.ug_hijack(_r(belt_type="input", direction="south"), "underground-belt", 63.5, 70.5, "south",
                           "input", ours) is None
    assert zones.ug_hijack(_r(belt_type="output", direction="south", pairs_with=[63.5, 70.5]), "underground-belt",
                           63.5, 74.5, "south", "output", ours) is None


def test_paired_with_another_lines_underground_or_flipped_is_a_hijack():
    ours = {(63.5, 74.5), (63.5, 78.5)}
    why = zones.ug_hijack(_r(belt_type="output", direction="south", pairs_with=[63.5, 71.5]), "underground-belt",
                          63.5, 74.5, "south", "output", ours)
    assert why and "(63.5, 71.5)" in why
    why = zones.ug_hijack(_r(belt_type="output", direction="west", pairs_with=[-10.5, 143.5]), "underground-belt",
                          -13.5, 143.5, "east", "input", ours | {(-10.5, 143.5)})
    assert why and "facing west" in why


def test_place_steps_takes_a_hijacking_underground_back_up_and_leaves_a_gap(monkeypatch):
    import fab.build
    monkeypatch.setattr(fab.build, "_retry", lambda w, tiles, fn: fn())
    picked = []
    run = NS(place=lambda name, x, y, d, bt: _r(belt_type="output", direction="south", pairs_with=[63.5, 71.5]))
    w = NS(run=run, clear=lambda t: None, near=lambda x, y: None, pos=(0.0, 0.0), used=set(), inventory={},
           pickup=lambda *e: picked.append(e) or True, observe=lambda *a, **k: {"entities": []})
    step = NS(name="underground-belt", x=63.5, y=74.5, direction="south", belt_type="output", tiles=[(63, 74)],
              recipe=None, kind="belt")
    placed, failed, gaps = zones.place_steps(w, [step], set())
    assert placed == 0 and picked and "another line" in failed[0] and gaps


def test_a_bus_lay_for_a_segment_that_took_over_adopts_the_old_bus_first(monkeypatch):
    """Eval green-d1de4b: a slot factory's "bus first" laid segment 2's bus as a second site on top of segment 1's
    live bus; its undergrounds paired into the old pairs and cut copper and iron to every factory."""
    from brain.modules import Site
    calls, sites = [], {}
    old = Site("bus", {"segment": 1, "laid": [], "placed": [], "ports": []}, (0, 0))

    def adopt(crew, n):
        calls.append(n)
        old.params["segment"] = n
        sites[n] = old
        return "segment 1's bus is segment 2's now"
    monkeypatch.setattr(zones, "adopt_bus", adopt)
    monkeypatch.setattr(zones, "bus_site", lambda crew, n, create=False: sites.get(n))
    monkeypatch.setattr(zones, "oil_lines", lambda crew, seg: set())
    monkeypatch.setattr(zones, "feed_ports", lambda crew, n: 0)
    monkeypatch.setattr(zones, "update_head", lambda crew, n, extra=(): [])
    seg = NS(jobs=lambda: {"bus:poles": []})
    old.params["laid"] = ["poles"]
    crew = NS(zones=NS(segment=lambda n: seg))
    msg = zones.lay_bus(crew, 2, [])
    assert calls == [2] and "segment 2's now" in msg
    zones.lay_bus(crew, 2, [])
    assert calls == [2]                                   # adopted once: the site is segment 2's from then on


def test_the_labs_keep_their_old_design_until_the_new_eras_pack_is_made(monkeypatch):
    """Eval blue-3682a2: segment 2's bus goal took the labs up for their blue lane long before any blue pack: the
    research stopped and red and green backed up to a halt."""
    from brain.modules import Base, Site
    blk = NS(slot=NS(id="science-0"), ok=True, growth=False, key="labs#0", product="labs",
             spec=NS(kind="labs", labs=8), ports=[{"io": "in", "item": "chemical-science-pack"}])
    z = NS(opened={2: {"rework": [{"key": "labs#0", "slot": "science-0", "labs": True, "product": "labs"}]}},
           segment=lambda n: NS(blocks=[blk]))
    base = Base()
    labs = base.add(Site("labs", {"segment_block": "labs#0", "slot": "science-0"}, (0, 0)))
    made, removed = set(), []
    crew = NS(zones=z, base=base, makes=lambda p: p in made, urgent=[],
              remove=lambda sid, force=False: removed.append(sid) or "removed")
    monkeypatch.setattr(zones, "_propose", lambda crew, goal: crew.urgent.append(goal) or True)
    monkeypatch.setattr(zones, "_propose_front", lambda crew, goal: crew.urgent.append(goal) or True)
    notes = zones.rework_old(crew, 2)
    assert removed == [] and "keeps its design" in notes[0] and not z.opened[2]["rework"][0].get("done")
    made.add("chemical-science-pack")
    zones.rework_old(crew, 2)
    assert removed == [labs.id] and z.opened[2]["rework"][0]["done"]


def test_adoption_walks_back_to_the_newest_bus_that_stands():
    """Eval green-d1de4b: segment 3 opened while segment 2's bus was never laid; adopt_bus found no bus for 2 and
    a fresh site for 3 went down on top of segment 1's live bus."""
    from brain.modules import Base, Site
    st = NS(name="transport-belt", x=0.5, y=0.5, direction="north", belt_type=None, tiles=[(0, 0)])
    z = NS(opened={1: {}, 2: {"from": 1}, 3: {"from": 2}}, segment=lambda n: NS(jobs=lambda: {"bus:x": [st]}))
    base = Base()
    one = base.add(Site("bus", {"segment": 1, "placed": [["transport-belt", 0.5, 0.5]]}, (0, 0),
                        entities=[("transport-belt", 0.5, 0.5, "north")]))
    crew = NS(zones=z, base=base, w=NS(doing=lambda *a: None, pickup=lambda *e: True))
    note = zones.adopt_bus(crew, 3)
    assert one.params["segment"] == 3 and "segment 1's bus is segment 3's" in note
