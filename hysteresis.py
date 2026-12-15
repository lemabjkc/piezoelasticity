import numpy as np

def simulate_bouc_wen(u, dt, p):
    A, beta, gamma, n, d = p
    z = 0.0
    u_dot = np.gradient(u, dt)
    out = np.zeros_like(u)
    for k in range(len(u)):
        ud = u_dot[k]
        z = z + dt * (A * ud - beta * abs(ud) * z * (abs(z) ** (n - 1))
                      - gamma * ud * (abs(z) ** n))
        out[k] = d * u[k] - z
    return out

def fit_initial_guess(u_max=10.0, u_in_max=100.0, du=2.0):
    d = u_max / u_in_max
    A_over_beta = 0.75 * du / 2.0
    beta = d / A_over_beta
    gamma = 0.5 * beta
    return dict(A=d, beta=beta, gamma=gamma, n=1, d=d)

def run_hysteresis_example():
    f = 1.0
    dt = 1.0 / (100.0 * f)
    t = np.arange(0, 2.0 / f, dt)
    u_in = 50.0 * (1.0 - np.cos(2 * np.pi * f * t))
    p = [0.1, 0.133, 0.067, 1.0, 0.1]
    u = simulate_bouc_wen(u_in, dt, p)
    return t, u_in, u

if __name__ == "__main__":
    print("initial guess:", fit_initial_guess())
