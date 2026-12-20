
import pytest

def classify_mass(value):
    if value < 3500:
        return "Light"
    elif value <= 4500:
        return "Medium"
    else:
        return "Heavy"


def average(values):
    return sum(values) / len(values)


def test_classify_mass():
    assert classify_mass(3000) == "Light"
    assert classify_mass(4000) == "Medium"
    assert classify_mass(5000) == "Heavy"


def test_average():
    assert average([2000, 4000]) == 3000
    assert average([3000, 5000]) == 4000


def test_classify_mass_boundary():
    assert classify_mass(3500) == "Medium"
    assert classify_mass(4500) == "Medium"
