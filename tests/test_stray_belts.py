"""Belts an undone link left behind are taken up before they join another link's tunnel (stream run 1204: a stray
underground cut a coal belt, and a boiler and two new iron columns got no coal)."""

from types import SimpleNamespace

from brain.crew import Crew
from brain.modules import Base


def _crew(entities, reachable=True):
    c = Crew.__new__(Crew)
    tile = lambda n, x, y, d="north": {(int(x // 1), int(y // 1))}
    w = SimpleNamespace(entities=entities, footprint=tile, used={(int(x // 1), int(y // 1)) for x, y in entities})

    def pickup(name, x, y, d="north"):
        if reachable:
            w.used -= tile(name, x, y)
            w.entities.pop((x, y), None)
        return reachable
    w.pickup = pickup
    c.w, c.base, c.log, c._minute = w, Base(), (lambda *a: None), (lambda: 10.0)
    c.links = [{"entities": [("underground-belt", 0.5, 0.5, "east"), ("underground-belt", 5.5, 0.5, "east")]}]
    return c


def _world():
    names = {(0.5, 0.5): ("underground-belt", "east"), (5.5, 0.5): ("underground-belt", "east"),
             (3.5, 0.5): ("underground-belt", "east"), (2.5, 0.5): ("transport-belt", "east"),
             (3.5, -0.5): ("underground-belt", "north"), (30.5, 0.5): ("transport-belt", "east")}
    return {p: {"name": n, "direction": d} for p, (n, d) in names.items()}


def test_a_loose_underground_in_a_links_tunnel_comes_up_with_its_belts():
    c = _crew(_world())
    assert c.sweep_strays()
    assert (3.5, 0.5) not in c.w.entities and (2.5, 0.5) not in c.w.entities
    assert {(0.5, 0.5), (5.5, 0.5), (30.5, 0.5)} <= set(c.w.entities)
    assert c.sweep_strays() is None


def test_what_an_undo_cannot_reach_is_remembered_and_rests():
    c = _crew({(9.5, 9.5): {"name": "underground-belt", "direction": "east"}}, reachable=False)
    c._undo([("underground-belt", 9.5, 9.5, "east")])
    assert c.strays == [("underground-belt", 9.5, 9.5, "east")]
    assert (9, 9) in c.ug_cover()["ew"]                       # no new tunnel through it meanwhile
    assert c.sweep_strays() is None and c.strays and c._stray_rest > 10
