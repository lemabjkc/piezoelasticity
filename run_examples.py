from piezo.harvester import run_harvester_example
from piezo.hysteresis import fit_initial_guess
from piezo.sensor import sensor_example

if __name__ == "__main__":
    print("=== Harvester ===")
    h = run_harvester_example()
    print(f"EI={h['sec']['EI']:.4f} N·m^2, m={h['sec']['m']:.4f} kg/m")
    print(f"theta={h['sec']['theta']:.3e} C/m, Cp={h['sec']['Cp']:.3e} F")
    print(f"f1={h['f1']:.1f} Hz, |V0|={abs(h['V0']):.3f} V, P={h['P']*1e6:.2f} uW")

    print("=== Sensor ===")
    s = sensor_example()
    print(f"Q0={s['Q0']*1e9:.3f} nC, Vprop={s['Vprop']:.3f} V, "
          f"Vcharge={s['Vcharge']:.3f} V, fL={s['fL']:.2e} Hz, tau={s['tau']:.0f} s")

    print("=== Hysteresis ===")
    print("initial guess:", fit_initial_guess())
