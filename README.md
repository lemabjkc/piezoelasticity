# Piezoelasticity: numerical examples
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25252724.svg)](https://doi.org/10.5281/zenodo.25252724)
Supplementary Python code for the paper **«Прикладные задачи пьезоупругости»** (A. R. Aliev).

The repository reproduces the numerical examples of Section 3:

- `piezo/harvester.py` — cantilevered piezoelectric energy harvester (Sections 1.5, 3.1);
- `piezo/hysteresis.py` — Bouc–Wen hysteresis model and initial guess for PSO (Section 3.2);
- `piezo/sensor.py` — piezoelectric force sensor with voltage-mode and charge-mode amplifiers (Section 3.3).

## Results

### 3.1 Сборщик энергии (`python run_harvester.py`)

```text
=== Harvester (Section 3.1) ===
EI = 0.0359 N·m^2
m  = 0.0540 kg/m
theta = -8.400e-09 C/m
Cp = 2.878e-08 F
f1 = 182.6 Hz
|V0| = 0.112 V
P = 0.06 uW 
```

### 3.2 Идентификация гистерезиса (`python run_hysteresis.py`)

```text
=== Hysteresis (Section 3.2) ===
initial guess: {'A': 0.1, 'beta': 0.13333333333333333, 'gamma': 0.06666666666666667, 'n': 1, 'd': 0.1}
```

### 3.3 Датчик (`python run_sensor.py`)

```text
=== Sensor (Section 3.3) ===
Q0 = 3.000 nC
Vprop = 0.857 V
Vcharge = 3.000 V
fL = 1.59e-04 Hz
tau = 3500 s
```
