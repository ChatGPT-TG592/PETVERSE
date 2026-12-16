import pytest
from petverse_api.simulation import Needs, advance_needs
from petverse_api.enums import Species


def test_needs_are_clamped():
    needs = Needs(hunger=2)
    result = advance_needs(needs, 24 * 3600, Species.DOG)
    assert 0 <= result.hunger <= 100
    assert result.hunger == 0


def test_negative_elapsed_time_does_not_increase_needs():
    needs = Needs()
    result = advance_needs(needs, -3600, Species.DOG)
    assert result.hunger == 80