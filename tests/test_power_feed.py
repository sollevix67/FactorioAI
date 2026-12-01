"""Power is fed automatically or replaced (run 20261201-132334: station 9 grew to 3 boilers while hand-fed, the coal
belt reached one chest, the other two ran dry again and again and the character could not reach them)."""

from types import SimpleNamespace

from brain import assess
from brain.modules import Base, Site

KN = SimpleNamespace(unlocked={"underground-belt", "long-handed-inserter", "transport-belt"})


def _station(ports: int, chests: int = 3, fuel="belt"):
    base = Base()
    s = base.add(Site("steam_power", {"fuel": fuel, "ports": [
        {"item": "coal", "chest": [i, 0], "fuel": True} for i in range(ports)]}, (0, 0)))
    s.chests = [(i + 0.5, 0.5, "coal-in") for i in range(chests)]
    return SimpleNamespace(base=base, kn=KN), s


def test_a_station_with_hand_fed_boilers_grows_belt_fed_ones_by_itself():
    crew, s = _station(ports=1)
    out = assess.hand_fed_power_alerts(crew)
    assert len(out) == 1 and out[0]["level"] == "urgent"
    assert out[0]["key"].startswith(assess.SOON) and not out[0]["key"].startswith(assess.CRITICAL)
    assert out[0]["fix"] == {"do": "grow", "site": s.id, "count": 4}
    d = assess.RuleAssessor().decide({}, out, set())        # the rule floor queues it, nothing is paused
    assert d["urgent_goals"] == [out[0]["fix"]] and not d["interrupt"]


def test_once_belt_fed_boilers_outnumber_the_hand_fed_ones_nothing_more_is_asked():
    crew, s = _station(ports=3, chests=5)
    assert assess.hand_fed_power_alerts(crew) == []


def test_a_station_no_belt_port_fits_is_replaced_by_a_belt_fed_one():
    crew, s = _station(ports=0, chests=1, fuel="hand")
    out = assess.hand_fed_power_alerts(crew)
    assert out[0]["fix"]["do"] == "replace" and out[0]["fix"]["with"]["module"] == "steam_power"
    assert out[0]["fix"]["with"]["no_grow"] is True


def test_before_coal_belts_hand_feeding_is_the_way():
    crew, s = _station(ports=0, chests=2, fuel="hand")
    crew.kn = SimpleNamespace(unlocked={"transport-belt"})
    assert assess.hand_fed_power_alerts(crew) == []
