import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "skills/honest-simulation-results/scripts"))

import ideal_reader  # noqa: E402


def test_the_formula_holds_on_a_flat_background_and_fails_beside_an_edge():
    ideal_reader.main()


def test_no_lesion_gives_the_false_alarm_rate():
    # With nothing to see, a reader is right only as often as they raise a false alarm.
    assert abs(ideal_reader.formula(0.0) - ideal_reader.FALSE_ALARMS) < 0.001
