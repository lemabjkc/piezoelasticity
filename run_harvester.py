from piezo.harvester import run_harvester_example

if __name__ == "__main__":
    h = run_harvester_example()
    print("=== Harvester (Section 3.1) ===")
    print(f"EI = {h['sec']['EI']:.4f} N·m^2")
    print(f"m  = {h['sec']['m']:.4f} kg/m")
    print(f"theta = {h['sec']['theta']:.3e} C/m")
    print(f"Cp = {h['sec']['Cp']:.3e} F")
    print(f"f1 = {h['f1']:.1f} Hz")
    print(f"|V0| = {abs(h['V0']):.3f} V")
    print(f"P = {h['P']*1e6:.2f} uW")
