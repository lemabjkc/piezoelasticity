from piezo.harvester import run_harvester_example
from piezo.sensor import sensor_example

def test_harvester_orders():
    h = run_harvester_example()
    assert 100 < h['f1'] < 300
    assert 1e-6 < h['P'] < 1e-3
    assert abs(abs(h['V0']) - 1.0) < 0.5

def test_sensor_values():
    s = sensor_example()
    assert abs(s['Q0'] - 3e-9) < 1e-15
    assert abs(s['Vprop'] - 3/3.5) < 1e-6
    assert abs(s['Vcharge'] - 3.0) < 1e-9
    assert abs(s['fL'] - 1.59e-4) < 1e-5
    assert abs(s['tau'] - 3500.0) < 1.0
