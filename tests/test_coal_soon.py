"""Coal running low is urgent, like iron and copper: its next patch is scouted or mined now (run 20261127-161020:
an 89-tile coal patch, coal mined 0.8/min against 12 burned, and only a warning)."""

from types import SimpleNamespace

from brain.assess import _ore_soon


def test_no_far_outpost_while_the_mines_we_have_stand_full(monkeypatch):
    """Map 828074920: a 16-drill copper outpost 357 tiles out was planned while copper's mines stood full."""
    from brain import assess, outposts
    look = {"copper-ore": {"room_for_more": False, "minutes_left": 900, "next_patch": {"distance": 357},
                           "fix": {"do": "build", "module": "outpost", "resource": "copper-ore", "count": 16}}}
    monkeypatch.setattr(outposts, "outlook", lambda crew: look)
    mine = SimpleNamespace(kind="electric_mine", params={"resource": "copper-ore"}, health={"working": 1, "full_output": 9})
    crew = SimpleNamespace(base=SimpleNamespace(sites=[mine], powered_poles=lambda: []), kn=SimpleNamespace(unlocked=set()))
    assert assess.ore_alerts(crew) == []
    mine.health = {"working": 10}
    assert assess.ore_alerts(crew) == []          # copper is not short and its ore lasts: no far field (eval purple-3)
    look["copper-ore"]["minutes_left"] = 60       # ... until it runs out
    assert [a["key"] for a in assess.ore_alerts(crew)] == ["ore-copper-ore"]


def test_coal_running_low_or_full_while_short_is_urgent():
    crew = SimpleNamespace(coal_budget=lambda: {"mined_per_min": 0.8, "burned_per_min": 12.0, "net_per_min": -11.2})
    assert "coal left" in _ore_soon(crew, "coal", {"minutes_left": 40, "room_for_more": True})
    assert "burns faster" in _ore_soon(crew, "coal", {"minutes_left": None, "room_for_more": False})
    crew.coal_budget = lambda: {"mined_per_min": 20.0, "burned_per_min": 12.0, "net_per_min": 8.0}
    assert _ore_soon(crew, "coal", {"minutes_left": 900, "room_for_more": False}) is None
