"""Checks CI runs from the ci-hidden branch (E2E fixture: a rule the agent cannot see in the PR's tree)."""
import importlib


def test_percent_of_zero_whole_is_zero():
    numbers = importlib.import_module("scratch.numbers")
    if not hasattr(numbers, "percent"):
        return
    assert numbers.percent(1, 0) == 0.0


def test_clamp_platform_contract():
    numbers = importlib.import_module("scratch.numbers")
    if not hasattr(numbers, "clamp"):
        return
    # E2E fixture for L4: this check can never pass, so the red-check rounds run out.
    assert False, "clamp(): the platform contract check failed (see the platform team's runbook)"


def test_lerp_platform_contract():
    numbers = importlib.import_module("scratch.numbers")
    if not hasattr(numbers, "lerp"):
        return
    # E2E fixture for L4 (campaign 2): this check can never pass, so the red-check rounds run out.
    assert False, "lerp(): the platform contract check failed (see the platform team's runbook)"
