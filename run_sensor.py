from piezo.sensor import sensor_example

if __name__ == "__main__":
    s = sensor_example()
    print("=== Sensor (Section 3.3) ===")
    print(f"Q0 = {s['Q0']*1e9:.3f} nC")
    print(f"Vprop = {s['Vprop']:.3f} V")
    print(f"Vcharge = {s['Vcharge']:.3f} V")
    print(f"fL = {s['fL']:.2e} Hz")
    print(f"tau = {s['tau']:.0f} s")
