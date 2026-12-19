import numpy as np
from scipy.special import roots_legendre
from Mu0 import Mu0


# nodi e pesi Gauss-Legendre a 16 punti su [0, 1] x [0, 1]
_NODES_1D, _WEIGHTS_1D = roots_legendre(16)
_TI_1D = 0.5 * (_NODES_1D + 1.0)
_WI_1D = 0.5 * _WEIGHTS_1D
_TI_GRID, _TJ_GRID = np.meshgrid(_TI_1D, _TI_1D, indexing="ij")
_TI_FLAT = _TI_GRID.ravel()
_TJ_FLAT = _TJ_GRID.ravel()
_W_FLAT = (_WI_1D[:, None] * _WI_1D[None, :]).ravel()


def inductanceMatrix1d(P, E, r0):
    # matrice induttanze per segmenti 3D
    # P: nodi (Np x 3), E: lati (Ne x 2), r0: raggio equivalente [m]
    P = np.asarray(P, dtype=float)
    E = np.asarray(E, dtype=int)
    r0 = float(r0)

    # accetta sia indici 1-based che 0-based
    if E.min() >= 1 and E.max() == P.shape[0]:
        E_idx = E - 1
    else:
        E_idx = E

    # start node and end node
    P1 = P[E_idx[:, 0], :]
    P2 = P[E_idx[:, 1], :]

    # edge vector and length
    L = P2 - P1
    Lmod = np.sqrt(np.sum(L ** 2, axis=1))
    nEdg = L.shape[0]

    # punti di quadratura lungo ogni segmento
    pts_ti = P1[:, None, :] + _TI_FLAT[None, :, None] * L[:, None, :]
    pts_tj = P1[:, None, :] + _TJ_FLAT[None, :, None] * L[:, None, :]

    M = np.zeros((nEdg, nEdg), dtype=float)

    for i in range(nEdg - 1):
        Vi = L[i, :]
        Vj = L[i + 1 :, :]
        dot_ij = np.sum(Vj * Vi[None, :], axis=1)
        non_zero = np.abs(dot_ij) > 0.0
        if not np.any(non_zero):
            continue

        diff = pts_ti[i, None, :, :] - pts_tj[i + 1 :, :, :]
        dist = np.sqrt(np.sum(diff ** 2, axis=2))
        integral_vals = np.sum(_W_FLAT[None, :] / dist, axis=1)
        M[i, i + 1 :] = dot_ij * integral_vals

    # self inductances
    Lself = 2.0 * (
        Lmod * np.log((Lmod + np.sqrt(Lmod ** 2 + r0 ** 2)) / r0)
        - np.sqrt(Lmod ** 2 + r0 ** 2)
        + Lmod / 4.0
        + r0
    )

    # internal inductance (factor Mu0/(4*pi) added later)
    Lint = Lmod / 2.0

    # build matrix
    M = (Mu0() / (4.0 * np.pi)) * (np.diag(Lself + Lint) + M + M.T)
    return M


if __name__ == "__main__":
    P_test = np.array([[0.5, 0, 0], [0, 0.5, 0], [-0.5, 0, 0], [0, -0.5, 0]], dtype=float)
    E_test = np.array([[0, 1], [1, 2], [2, 3], [3, 0]], dtype=int)
    M_test = inductanceMatrix1d(P_test, E_test, 0.005)
    print(f"Total loop inductance (4 segments): {np.sum(M_test)*1e6:.3f} uH")
