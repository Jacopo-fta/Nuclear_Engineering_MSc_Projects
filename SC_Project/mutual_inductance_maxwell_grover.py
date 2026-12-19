import numpy as np
from scipy.special import ellipk, ellipe


def mutual_inductance_maxwell_grover(R1, R2, d, mu0=4e-7 * np.pi):
    # mutua induttanza tra due spire coassiali (Maxwell/Grover)
    # R1, R2 raggi [m], d distanza assiale [m]
    R1 = np.asarray(R1, dtype=float)
    R2 = np.asarray(R2, dtype=float)
    d = np.asarray(d, dtype=float)

    k2 = 4.0 * R1 * R2 / ((R1 + R2) ** 2 + d ** 2)
    k = np.sqrt(k2)
    K = ellipk(k2)
    E = ellipe(k2)
    M = mu0 * np.sqrt(R1 * R2) * ((2.0 / k - k) * K - (2.0 / k) * E)
    return M


if __name__ == "__main__":
    M_test = mutual_inductance_maxwell_grover(0.5, 0.5, 0.02)
    print(f"M test: {M_test*1e6:.3f} uH")
