"""Repairs stay on their own site and stop when they get nowhere (run 20261201-132334, minute 436: the repair of
segment 3's planned bus, not live yet, took up 45 working pieces of segment 1's live bus, green science fell from
33/min to 0, and the repair walked 97 game minutes on pieces that could never go down)."""

from types import SimpleNamespace

from brain import gaps
from brain.modules import Base, Site
from brain.world import BuildError


def _gap(x, y, name="transport-belt"):
    return {"name": name, "x": x, "y": y, "dir": "north", "tries": 0}


def _crew(base, live=(1,), w=None):
    return SimpleNamespace(base=base, zones=SimpleNamespace(live=lambda: list(live)), w=w,
                           unlock_items=lambda items: None, make=lambda need, extra=False: None)


def test_a_bus_of_a_segment_not_live_raises_no_alert_and_is_not_repaired():
    base = Base()
    live = base.add(Site("bus", {"segment": 1, "placed": [], "gaps": [_gap(0.5, 0.5)]}, (0, 0)))
    future = base.add(Site("bus", {"segment": 3, "placed": [], "gaps": [_gap(1.5, 0.5), _gap(2.5, 0.5)]}, (0, 0)))
    crew = _crew(base, w=SimpleNamespace())             # any use of the world would fail
    assert [a["fix"] for a in gaps.alerts(crew)] == [{"do": "repair", "site": live.id}]
    done, left = gaps.repair(crew, future)
    assert done == 0 and "not live" in left[0]
    assert len(future.params["gaps"]) == 2 and all(g["tries"] == 0 for g in future.params["gaps"])   # kept, dormant


def test_take_wrong_leaves_a_piece_another_site_owns_and_takes_a_stray():
    base = Base()
    old = base.add(Site("bus", {"segment": 1, "placed": [["underground-belt", -41.5, 35.5]]}, (0, 0)))
    old.entities.append(("transport-belt", -41.5, 30.5, "north"))
    new = base.add(Site("bus", {"segment": 3, "placed": []}, (0, 0)))
    ground = {(-41.5, 30.5): "transport-belt", (-41.5, 35.5): "transport-belt", (-41.5, 50.5): "transport-belt"}
    taken = []
    w = SimpleNamespace(
        observe=lambda r, x, y, **k: {"entities": [{"name": ground[(x, y)], "x": x, "y": y, "direction": "north"}]},
        pickup=lambda name, x, y, d="north": taken.append((x, y)) or True)
    crew = _crew(base, w=w)
    assert not gaps._take_wrong(crew, new, "underground-belt", -41.5, 30.5, "north", "output")   # in its entities
    assert not gaps._take_wrong(crew, new, "underground-belt", -41.5, 35.5, "north", "input")    # on its record
    assert taken == []
    assert gaps._take_wrong(crew, new, "underground-belt", -41.5, 50.5, "north", "input")        # nobody's
    assert taken == [(-41.5, 50.5)]


def test_a_repair_stops_after_a_pass_that_places_nothing():
    base = Base()
    site = base.add(Site("factory", {"gaps": [_gap(k + 0.5, 0.5, "inserter") for k in range(25)]}, (0, 0)))
    tried = []

    def place(name, x, y, d, tiles):
        tried.append((x, y))
        raise BuildError("cannot_place")
    w = SimpleNamespace(pos=(0.0, 0.0), place=place, footprint=lambda *a: set())
    done, left = gaps.repair(_crew(base, w=w), site)
    assert done == 0 and len(tried) == gaps.PASS
    assert "15 not tried" in left[-1]
    assert sorted(g["tries"] for g in site.params["gaps"]) == [0] * 15 + [1] * 10


def test_a_plain_bus_belt_facing_the_wrong_way_on_its_own_tile_is_taken_up_and_laid_right(monkeypatch):
    """Eval red-d1de4b: red's copper tap stood west where the bus plans north; the game refuses a place on an
    occupied tile ("rotate it instead"), and two repairs failed on it for 50 game minutes."""
    base = Base()
    site = base.add(Site("bus", {"segment": 1, "placed": [], "gaps": [_gap(-12.5, 144.5)]}, (0, 0)))
    ground = {(-12.5, 144.5): {"name": "transport-belt", "x": -12.5, "y": 144.5, "direction": "west"}}
    taken = []

    def place(name, x, y, d, tiles):
        if (x, y) in ground:
            raise BuildError("cannot_place a belt is already there: rotate it instead")
        ground[(x, y)] = {"name": name, "x": x, "y": y, "direction": d}

    def pickup(name, x, y, d="north"):
        taken.append((x, y, d))
        return bool(ground.pop((x, y), None))
    w = SimpleNamespace(pos=(0.0, 0.0), place=place, footprint=lambda *a: set(), pickup=pickup,
                        observe=lambda r, x, y, **k: {"entities": [e for e in ground.values()]})
    crew = _crew(base, w=w)
    monkeypatch.setattr(gaps, "_drop_standing", lambda crew, site, todo: todo)
    done, left = gaps.repair(crew, site)
    assert done == 1 and taken == [(-12.5, 144.5, "west")]
    assert ground[(-12.5, 144.5)]["direction"] == "north"
