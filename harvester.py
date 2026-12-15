import numpy as np

def beam_section(L, b, hs, hp, Es, Ep, rho_s, rho_p, e31, eps33, R=1e5):
    """Параметры сечения и коэффициенты модального уравнения (статья, (16)-(18))."""
    Is = b * hs**3 / 12.0
    Ip = b * hp**3 / 12.0 + b * hp * ((hs + hp) / 2.0) ** 2
    EI = Es * Is + Ep * Ip
    m = rho_s * b * hs + rho_p * b * hp
    theta = e31 * b * hp * (hs + hp) / 2.0
    Cp = eps33 * b * L / hp
    return dict(Is=Is, Ip=Ip, EI=EI, m=m, theta=theta, Cp=Cp)

def first_frequency(EI, m, L, lam1=1.87510407):
    """Первая частота консольной балки (статья, (15))."""
    w1 = (EI / m) ** 0.5 * (lam1 / L) ** 2
    return w1, w1 / (2.0 * np.pi)

def mode_shape(x, L, lam):
    """Ненормированная собственная форма консольной балки."""
    beta = lam / L
    sigma = (np.sinh(lam) - np.sin(lam)) / (np.cosh(lam) + np.cos(lam))
    return (np.cosh(beta * x) - np.cos(beta * x)
            - sigma * (np.sinh(beta * x) - np.sin(beta * x)))

def mass_normalized_phi(x, L, lam, m):
    """Собственная форма, нормированная условием m * int phi^2 dx = 1."""
    phi = mode_shape(x, L, lam)
    norm = np.sqrt(m * np.trapezoid(phi**2, x))
    return phi / norm

def voltage_amplitude(w, chi1, F10, Cp, R, zeta1, w1):
    """Амплитуда напряжения по (17) для первой моды."""
    denom = (1j * w * Cp + 1.0 / R) * (-w**2 + 1j * 2.0 * zeta1 * w1 * w + w1**2) \
            + 1j * w * chi1**2
    return 1j * w * chi1 * F10 / denom

def power(V0, R):
    """Средняя мощность на нагрузке (18)."""
    return abs(V0) ** 2 / (2.0 * R)

def run_harvester_example():
    L = 0.05
    b = 0.01
    hs = 5e-4
    hp = 2e-4
    Es = 2e11
    Ep = 6e10
    rho_s = 7800.0
    rho_p = 7500.0
    e31 = -12.0
    eps0 = 8.854e-12
    eps33 = 1300.0 * eps0
    R = 1e5

    sec = beam_section(L, b, hs, hp, Es, Ep, rho_s, rho_p, e31, eps33, R)
    w1, f1 = first_frequency(sec['EI'], sec['m'], L)

    lam1 = 1.87510407
    x = np.linspace(0.0, L, 20001)
    phi = mass_normalized_phi(x, L, lam1, sec['m'])

    phi_prime_L = np.gradient(phi, x)[-1]
    int_phi = np.trapezoid(phi, x)

    chi1 = sec['theta'] / sec['m'] * phi_prime_L

    W0 = 10e-6
    F10 = -sec['m'] * (W0 * w1**2) * int_phi

    V0 = voltage_amplitude(w1, chi1, F10, sec['Cp'], R, 0.01, w1)
    P = power(V0, R)

    return dict(sec=sec, w1=w1, f1=f1, phi_prime_L=phi_prime_L,
                int_phi=int_phi, chi1=chi1, F10=F10, V0=V0, P=P)

if __name__ == "__main__":
    r = run_harvester_example()
    print("Is, Ip:", r['sec']['Is'], r['sec']['Ip'])
    print("EI:", r['sec']['EI'])
    print("m:", r['sec']['m'])
    print("theta:", r['sec']['theta'])
    print("Cp:", r['sec']['Cp'])
    print("f1, Hz:", r['f1'])
    print("|V0|, V:", abs(r['V0']))
    print("P, uW:", r['P'] * 1e6)
