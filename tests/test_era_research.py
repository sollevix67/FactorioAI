"""Research follows the floorplan era (brain/era_research.py). Run 4f7178: while blue science was not automated
the labs worked on modules, battery and concrete, and the overseer had to drop a premature tech by hand."""

from types import SimpleNamespace

import pytest

from brain import zones
from brain.crew import Crew
from brain.era_research import drop_off_era, hold
from brain.knowledge import Knowledge
from brain.modules import Base, Site

RED, GREEN, BLUE = "automation-science-pack", "logistic-science-pack", "chemical-science-pack"
# tech: (prerequisites, recipes it unlocks, packs it costs)
TECHS = {"automation": ([], ["assembling-machine-1", "long-handed-inserter"], [RED]),
         "logistics": ([], ["underground-belt"], [RED]),
         "logistic-science-pack": ([], [GREEN], [RED]),
         "logistics-2": (["logistics", "logistic-science-pack"], ["fast-transport-belt"], [RED, GREEN]),
         "steel-processing": ([], ["steel-plate"], [RED]),
         "plastics": (["logistic-science-pack"], ["plastic-bar"], [RED, GREEN]),
         "sulfur-processing": (["logistic-science-pack"], ["sulfur"], [RED, GREEN]),
         "advanced-circuit": (["plastics"], ["advanced-circuit"], [RED, GREEN]),
         "engine": (["steel-processing"], ["engine-unit"], [RED, GREEN]),
         "chemical-science-pack": (["advanced-circuit", "sulfur-processing"], [BLUE], [RED, GREEN]),
         "production-science-pack": (["chemical-science-pack"], ["production-science-pack", "rail"], [RED, GREEN, BLUE]),
         "battery": ([], ["battery"], [RED, GREEN]),           # no prerequisite here: ready, and the cheapest
         "advanced-material-processing": (["steel-processing"], ["steel-furnace"], [RED])}


def _crew(made=(RED,), era_open=True):
    recipes = {r: {"products": [{"name": r, "type": "item", "amount": 1}], "ingredients": []}
               for _, unlocks, _ in TECHS.values() for r in unlocks}
    techs = {t: {"prerequisites": pre, "unlocks": unl, "unit_count": 10 if t == "battery" else 50,
                 "unit_ingredients": [{"name": p} for p in packs]} for t, (pre, unl, packs) in TECHS.items()}
    kn = Knowledge({"recipes": recipes, "technologies": techs})
    kn.researched |= {"automation", "logistics", "logistic-science-pack"}
    asked, logged = [], []
    crew = Crew.__new__(Crew)
    crew.kn, crew.base, crew.target_techs, crew.log = kn, Base(), [], logged.append
    crew.base.add(Site("labs", {"count": 8}, (0, 0)))
    crew.base.add(Site("factory", {"item": "x"}, (9, 0), chests=[(1.5, 1.5, p) for p in made]))
    crew.w = SimpleNamespace(act=lambda a: asked.append(a) or {"ok": True, "data": {"current": a["technologies"][0]}},
                             research={})
    crew.zones = SimpleNamespace(opened={1}, current=1, era_of=lambda n: n) if era_open else None
    return crew, asked, logged


@pytest.fixture(autouse=True)
def _zones_on(monkeypatch):
    monkeypatch.setattr(zones, "ENABLED", True)


def test_research_holds_to_the_eras_road_while_its_science_is_not_automated(monkeypatch):
    import brain.era_research as er
    monkeypatch.setattr(er, "furnaces_short", lambda crew: False)
    crew, asked, logged = _crew(made=(RED,))                  # era 1 live, green not automated
    why = hold(crew)
    assert why("chemical-science-pack") is None and why("plastics") is None    # the next era's gate and its prereqs
    assert why("logistics-2") is None and why("steel-processing") is None      # tier essentials
    assert why("battery") and why("production-science-pack")                   # era 4's input, era 3's pack
    assert why("advanced-material-processing")                                 # plates are not short
    monkeypatch.setattr(er, "furnaces_short", lambda crew: True)
    assert hold(crew)("advanced-material-processing") is None
    # green automated: blue is the aim, so era 3's techs open; battery (era 4) still waits
    crew, _, _ = _crew(made=(RED, GREEN))
    assert hold(crew)("production-science-pack") is None and hold(crew)("battery")
    # zones off / no era open: nothing held
    crew, _, _ = _crew(era_open=False)
    assert hold(crew) is None and drop_off_era(crew, "battery") is None


def test_an_off_era_pick_is_dropped_once_logged_and_idle_labs_get_an_era_tech(monkeypatch):
    import brain.era_research as er
    monkeypatch.setattr(er, "furnaces_short", lambda crew: False)
    crew, asked, logged = _crew(made=(RED, GREEN))
    msg = drop_off_era(crew, "battery")
    assert msg.startswith("dropped research battery") and "the labs were idle, so queued" in msg
    assert asked and asked[0]["technologies"][0] != "battery"          # the cheapest tech, battery, was skipped
    crew.w.research = {"current": "plastics"}
    assert drop_off_era(crew, "battery")
    assert len([m for m in logged if "dropped battery" in m]) == 1      # logged once


def test_labs_never_idle_for_the_rule_when_the_eras_road_has_nothing_the_packs_can_do(monkeypatch):
    """Run 20261130-103306, minute ~330: every red+green tech on the era's road was done, blue was not made, and
    the labs stood idle."""
    import brain.era_research as er
    monkeypatch.setattr(er, "furnaces_short", lambda crew: False)
    crew, asked, logged = _crew(made=(RED, GREEN))
    crew.kn.researched |= {"logistics-2", "steel-processing", "plastics", "sulfur-processing", "advanced-circuit",
                           "engine", "chemical-science-pack"}
    assert hold(crew)("battery")                                       # off the road: held by the rule
    pick = crew.auto_research()
    assert pick == "battery" and asked[-1]["technologies"] == ["battery"]


def test_research_the_overseer_orders_is_not_dropped_by_the_era_rule(monkeypatch):
    import brain.era_research as er
    monkeypatch.setattr(er, "furnaces_short", lambda crew: False)
    crew, asked, logged = _crew(made=(RED, GREEN))
    crew.research = lambda tech, wait=False: f"researching {tech}"
    goal = {"do": "research", "tech": "battery", "reflex": "overseer: packs pile up"}
    assert crew.research_goal(goal) == "researching battery"
    assert crew.research_goal({**goal, "reflex": "assessor: x"}).startswith("dropped research battery")


def test_filler_research_gives_way_to_the_roadmap_once_a_road_tech_is_ready(monkeypatch):
    """Run 20261130-150303: the labs spent packs on concrete while the road to blue science waited."""
    import brain.era_research as er
    monkeypatch.setattr(er, "furnaces_short", lambda crew: False)
    crew, asked, logged = _crew(made=(RED, GREEN))
    crew._minute = lambda: 100.0
    crew.target_techs = ["chemical-science-pack"]
    crew.kn.researched |= {"logistics-2", "steel-processing", "plastics", "sulfur-processing", "engine"}
    crew.kn.researched -= {"advanced-circuit"}
    crew.kn.techs["advanced-circuit"]["prerequisites"] = ["not-yet"]          # not researchable yet
    pick = crew.auto_research()
    assert pick and pick != "advanced-circuit" and crew._filler_research == pick      # filler so labs work
    crew.w.research = {"current": pick}
    assert crew.research_road_check() is None                                 # nothing on the road yet
    crew.kn.techs["advanced-circuit"]["prerequisites"] = []                   # now it can be researched
    crew._road_checked = -1e9
    assert crew.research_road_check() == "advanced-circuit"
    assert asked[-1] == {"type": "research", "technologies": ["advanced-circuit", pick], "mode": "replace"}
    assert crew._filler_research is None and any("back on the roadmap" in m for m in logged)
    # two fillers queued: the first in hand gives way too, and what was ordered stays queued
    crew._filler_research, crew._road_checked = "another", -1e9
    crew.w.research = {"current": pick, "queue": [pick, "another", "low-density-structure"]}
    assert crew.research_road_check() == "advanced-circuit"
    assert asked[-1]["technologies"] == ["advanced-circuit", "another", "low-density-structure", pick]


def test_ordered_research_is_never_switched():
    crew, asked, logged = _crew(made=(RED, GREEN))
    crew._minute = lambda: 100.0
    crew.w.research = {"current": "battery"}                                  # ordered, not filler
    assert crew.research_road_check() is None and not asked


def test_labs_do_not_stand_on_a_tech_whose_pack_does_not_come(monkeypatch):
    """Eval steady-bus-20: 2 blue packs made, the labs waited on a blue tech and red and green backed up."""
    import brain.era_research as er
    monkeypatch.setattr(er, "furnaces_short", lambda crew: False)
    crew, asked, logged = _crew(made=(RED, GREEN, BLUE))
    crew.w.stats = {"items": {RED: {"made": 500, "made_per_min": 0}, GREEN: {"made": 300, "made_per_min": 9},
                              BLUE: {"made": 2, "made_per_min": 0.1}}}
    crew.base.add(Site("factory", {"item": RED}, (20, 0), health={"full_output": 8}))
    crew.kn.researched |= {"chemical-science-pack"}
    crew.w.research = {"current": "production-science-pack", "progress": 0.02}
    crew._minute = lambda: 100.0
    pick = crew.research_road_check()
    assert pick and BLUE not in {i["name"] for i in crew.kn.techs[pick]["unit_ingredients"]}
    assert asked[-1]["technologies"] == [pick, "production-science-pack"]


def test_research_is_queued_while_builds_leave_the_foreman_no_rounds():
    crew, asked, logged = _crew(made=(RED, GREEN))
    crew._minute = lambda: 100.0
    rounds = []
    crew.foreman = SimpleNamespace(last=-1e9, _keep_labs_busy=lambda quiet=False: rounds.append(quiet))
    crew.w.research = {"progress": 0, "queue": {}}
    crew.research_road_check()
    assert rounds == [True]
    crew.research_road_check()                                                # once a minute
    assert len(rounds) == 1


def test_a_tech_queued_ahead_gives_way_to_one_earlier_on_the_road(monkeypatch):
    """Stream run 1204, minute 400: low-density-structure went before production-science-pack."""
    import brain.era_research as er
    monkeypatch.setattr(er, "furnaces_short", lambda crew: False)
    crew, asked, logged = _crew(made=(RED, GREEN))
    crew._minute = lambda: 100.0
    crew.target_techs = ["chemical-science-pack"]
    crew.kn.researched |= {"logistics-2", "steel-processing", "plastics", "sulfur-processing", "engine"}
    crew.kn.researched -= {"advanced-circuit"}
    crew.kn.techs["advanced-circuit"]["prerequisites"] = []
    crew.w.research = {"current": "battery", "queue": ["battery", "modules"]}
    crew._auto_picked = {"modules"}                                            # battery was ordered: it stays
    assert crew.research_road_check() is None and not asked
    crew._auto_picked, crew._road_checked = {"battery"}, -1e9
    assert crew.research_road_check() == "advanced-circuit"
    assert asked[-1]["technologies"] == ["advanced-circuit", "battery", "modules"]
