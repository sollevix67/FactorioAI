"""Holes in the floorplan's bus are found from the plan (run 20261130-150303: a gap in the bus's iron line to the gear
factory, its port counted as fed, red science starved for gears)."""

import math
from types import SimpleNamespace

from brain import gaps, zones
from brain.modules import Base, Site


def _step(name, x, y):
    return SimpleNamespace(name=name, x=x, y=y, direction="east", belt_type=None, recipe=None)


def test_a_starving_slot_factory_gets_its_missing_bus_pieces_queued(monkeypatch):
    base = Base()
    gear = base.add(Site("factory", {"item": "iron-gear-wheel", "segment_block": "make-iron-gear-wheel#0",
                                     "ports": [{"item": "iron-plate", "fed": ["link"], "end": [10, 10]}]}, (10, 12)))
    gear.health = {"waiting_for_source_items": 9, "item_ingredient_shortage": 5}
    bus = base.add(Site("bus", {"segment": 1, "laid": ["iron-plate"], "placed": []}, (0, 0)))
    steps = [_step("transport-belt", 8.5 + k, 9.5) for k in range(4)]
    blk = SimpleNamespace(ports=[{"io": "in", "item": "iron-plate", "tile": [10, 10]}])
    seg = SimpleNamespace(jobs=lambda: {"bus:iron-plate": steps, "bus:poles": []})
    z = SimpleNamespace(opened={1: {}}, live=lambda: [1], block_by_key=lambda k: blk, segment=lambda n: seg,
                        bus_check_at=100.0)                    # the whole-bus check ran just now: the slot's own look
    crew = SimpleNamespace(zones=z, base=base, _minute=lambda: 100.0)
    monkeypatch.setattr(zones, "ENABLED", True)
    monkeypatch.setattr(zones, "bus_site", lambda c, n, create=False: bus)
    on_ground = [{"name": "transport-belt", "x": s.x, "y": s.y} for s in steps if s.x != 10.5]   # one is missing
    monkeypatch.setattr(gaps, "look_tiles", lambda c, tiles, walk=False: (on_ground, set(tiles)))
    notes = zones.bus_audit(crew)
    assert notes and "1 planned piece" in notes[0] and "starving" in notes[0]
    assert [(g["name"], g["x"], g["y"]) for g in bus.params["gaps"]] == [("transport-belt", 10.5, 9.5)]
    assert gaps.alerts(crew)[0]["fix"] == {"do": "repair", "site": bus.id}
    assert zones.bus_audit(crew) == []                                     # looked at once per BUS_AUDIT_MIN


def test_an_unfed_port_is_left_to_the_link_step(monkeypatch):
    base = Base()
    s = base.add(Site("factory", {"item": "x", "segment_block": "k", "ports": [{"item": "iron-plate", "fed": None}]},
                      (0, 0)))
    s.health = {"waiting_for_source_items": 10}
    crew = SimpleNamespace(zones=SimpleNamespace(opened={1: {}}), base=base, _minute=lambda: 1.0)
    monkeypatch.setattr(zones, "ENABLED", True)
    assert zones.bus_audit(crew) == []


def test_a_long_line_is_looked_at_in_windows_inside_the_observe_radius():
    """Run 20261201-132334: the look at the gear line (300 tiles) was one observe, refused as too big, so the audit
    never ran and a missing underground starved red science for 170 minutes."""
    tiles = [(-38, y) for y in range(-100, 200)] + [(x, 200 - x) for x in range(-38, 100)]
    looks = []

    def observe(r, x, y, **k):
        looks.append((r, x, y))
        return {"entities": []}
    crew = SimpleNamespace(w=SimpleNamespace(pos=(0.0, 0.0), observe_range=10_000, observe=observe))
    ents, seen = gaps.look_tiles(crew, tiles)
    assert seen == set(tiles)
    assert len(looks) > 1 and all(r <= 48 for r, _, _ in looks)
    for t in tiles:                                    # every tile inside some look, which is a circle
        assert any(math.dist((t[0] + 0.5, t[1] + 0.5), (x, y)) <= r for r, x, y in looks)


def test_the_whole_bus_check_finds_a_missing_piece_far_down_a_laid_line(monkeypatch):
    base = Base()
    bus = base.add(Site("bus", {"segment": 1, "laid": ["iron-gear-wheel"], "placed": []}, (0, 0)))
    steps = [SimpleNamespace(name="transport-belt", x=-37.5, y=y + 0.5, direction="south", belt_type=None,
                             recipe=None) for y in range(0, 33)]
    steps.append(SimpleNamespace(name="underground-belt", x=-37.5, y=38.5, direction="south", belt_type="output",
                                 recipe=None))
    seg = SimpleNamespace(jobs=lambda: {"bus:iron-gear-wheel": steps})
    z = SimpleNamespace(opened={1: {}}, live=lambda: [1], segment=lambda n: seg)
    crew = SimpleNamespace(zones=z, base=base, _minute=lambda: 300.0)
    monkeypatch.setattr(zones, "ENABLED", True)
    monkeypatch.setattr(zones, "bus_site", lambda c, n, create=False: bus)
    ground = [{"name": s.name, "x": s.x, "y": s.y, "direction": "south"} for s in steps[:-1]]
    ground.append({"name": "underground-belt", "x": -37.5, "y": 38.5, "direction": "north", "belt_type": "input"})
    monkeypatch.setattr(gaps, "look_tiles", lambda c, tiles, walk=False: (ground, set(tiles)))
    notes = zones.bus_check(crew)
    assert notes and "1 planned piece" in notes[0]
    g = bus.params["gaps"][0]                          # a wrong-way stand-in does not count: the planned one is due
    assert (g["name"], g["x"], g["y"], g["dir"], g["type"]) == ("underground-belt", -37.5, 38.5, "south", "output")


def test_a_planned_piece_already_on_the_ground_counts_as_placed_not_as_a_gap(monkeypatch):
    """Run 20261201-132334: a repair put the underground down without a record, the next bus lay found it in the way
    and called it a hole, and the deciders picked the working piece up."""
    import automation_bot as ab
    st = SimpleNamespace(name="underground-belt", x=-37.5, y=38.5, direction="south", belt_type="output",
                         recipe=None, tiles=[(-38, 38)])

    def refuse(*a, **k):
        return {"ok": False, "code": "cannot_place"}
    w = SimpleNamespace(pos=(0.0, 0.0), clear=lambda t: None, near=lambda *a, **k: None, step_out=lambda t: None,
                        used=set(), inventory={}, run=SimpleNamespace(place=refuse),
                        observe=lambda r, **k: {"entities": [{"name": "underground-belt", "x": -37.5, "y": 38.5,
                                                              "direction": "south", "belt_type": "output"}]})
    monkeypatch.setattr("fab.build._retry", lambda w, tiles, fn: fn())
    done = set()
    placed, failed, gp = zones.place_steps(w, [st], done)
    assert (placed, failed, gp) == (1, [], []) and zones.step_key(st) in done


def test_a_bus_repair_drops_the_holes_whose_piece_already_stands(monkeypatch):
    """Run 20261201-132334: a new segment's bus lay called 2249 standing pieces holes."""
    base = Base()
    bus = base.add(Site("bus", {"segment": 3, "placed": [], "gaps": [
        {"name": "transport-belt", "x": 1.5, "y": 1.5, "dir": "east", "tries": 0},
        {"name": "transport-belt", "x": 2.5, "y": 1.5, "dir": "east", "tries": 0}]}, (0, 0)))
    ground = [{"name": "transport-belt", "x": 1.5, "y": 1.5, "direction": "east"}]
    monkeypatch.setattr(gaps, "look_tiles", lambda c, tiles, walk=False: (ground, set(tiles)))
    crew = SimpleNamespace(w=SimpleNamespace(pos=(0.0, 0.0)), base=base)
    left = gaps._drop_standing(crew, bus, gaps.pending(bus))
    assert [(g["x"], g["y"]) for g in left] == [(2.5, 1.5)]
    assert bus.params["placed"] == [["transport-belt", 1.5, 1.5]]
