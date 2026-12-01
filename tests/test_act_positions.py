"""act takes a position however a decider writes it (run 20261201-132334: {"at": {"x": -40, "y": 37}} crashed act
twice while the overseer tried to put a missing bus piece back)."""

from brain.crew import Crew


def test_a_position_written_as_x_and_y_keys_becomes_a_pair():
    assert Crew._act_norm({"op": "go", "at": {"x": -40, "y": 37}})["at"] == [-40, 37]
    assert Crew._act_norm({"op": "go", "at": "(-40, 37)"})["at"] == [-40.0, 37.0]
    assert Crew._act_norm({"op": "place", "x": 1.5, "y": 2.5, "entity": "x"})["at"] == [1.5, 2.5]
    assert Crew._act_norm({"op": "go", "at": [3, 4]})["at"] == [3, 4]
    assert Crew._act_norm({"op": "wait", "seconds": 5}) == {"op": "wait", "seconds": 5}


def test_the_cli_prints_any_sign():
    import io
    import sys
    from arena import cli
    out = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
    old = sys.stdout
    sys.stdout = out
    try:
        try:
            cli.main(["--help"])
        except SystemExit:
            pass
        print("about ≈ 5/min")
    finally:
        sys.stdout = old
