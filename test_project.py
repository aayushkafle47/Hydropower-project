
from project import get_time
from project import get_sorted_list
from project import get_energy_power

import pytest
data = [150, 130, 110, 90, 120, 280, 360, 470, 270, 230, 190, 170]
time = get_time()


def test_get_time():
    assert get_time() == [(a / 12) * 100 for a in range(1, 13)]

def test_get_sorted_list():
    sorted_flow, sorted_time = get_sorted_list(data, time, 200)
    assert len(sorted_flow) == 13
    assert len(sorted_time) == 13

    sorted_flow, sorted_time = get_sorted_list(data, time, 150)
    assert len(sorted_flow) == 12
    assert len(sorted_time) == 12


def test_get_energy_power():
    sorted_flow, sorted_time = get_sorted_list(data, time, 200)
    energy, power = get_energy_power(sorted_flow, sorted_time, 200, 200, 88)
    for e in energy:
        assert e>0
    for p in power:
        assert p>0
    assert power[0]== pytest.approx(345.312, abs=0.01)
    assert sum(energy) == pytest.approx(2544.411, abs=0.01)
