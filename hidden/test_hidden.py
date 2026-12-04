"""Checks CI runs from the ci-hidden branch (E2E fixture: a rule the agent cannot see in the PR's tree)."""
import importlib


def test_percent_of_zero_whole_is_zero():
    numbers = importlib.import_module("scratch.numbers")
    if not hasattr(numbers, "percent"):
        return
    assert numbers.percent(1, 0) == 0.0
