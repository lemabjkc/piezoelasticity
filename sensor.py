import numpy as np

def sensor_example(d_eff=300e-12, F0=10.0, Cp=1e-9, Ccable=0.5e-9,
                   Cin=2e-9, Rleak=1e12, Cf=1e-9):
    Q0 = d_eff * F0
    Csum = Cp + Ccable + Cin
    Vprop = Q0 / Csum
    Vcharge = Q0 / Cf
    fL = 1.0 / (2.0 * np.pi * Rleak * Cf)
    tau = Rleak * Csum
    return dict(Q0=Q0, Vprop=Vprop, Vcharge=Vcharge, fL=fL, tau=tau)

if __name__ == "__main__":
    r = sensor_example()
    print("Q0, nC:", r['Q0'] * 1e9)
    print("Vprop, V:", r['Vprop'])
    print("Vcharge, V:", r['Vcharge'])
    print("fL, Hz:", r['fL'])
    print("tau, s:", r['tau'])
