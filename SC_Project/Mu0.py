import numpy as np


def Mu0():
    # permeabilita magnetica del vuoto
    return 4e-7 * np.pi


if __name__ == "__main__":
    print("Mu0 =", Mu0(), "H/m")
