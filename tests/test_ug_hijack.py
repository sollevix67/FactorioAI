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
