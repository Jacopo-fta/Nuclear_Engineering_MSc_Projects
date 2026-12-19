# lancia in sequenza dimensionamento, design magnetico e simulazione accoppiata
import sys
import matplotlib.pyplot as plt

from dimensionamento_CICC_nuovissima import run_dimensionamento_CICC
from Step2_MagneticDesign_nuovissima import run_step2_magnetic_design
from Step6_optimusPrime_nuovissima_c import run_step6_optimus_prime


def main(show_plots=True):
    print("\n1/3 Dimensionamento CICC")
    run_dimensionamento_CICC(show_plots=False)

    print("\n2/3 Design magnetico")
    run_step2_magnetic_design(show_plots=False)

    print("\n3/3 Simulazione EM-TH")
    run_step6_optimus_prime(show_plots=False)

    if show_plots:
        plt.show()


if __name__ == "__main__":
    no_plot = "--no-plot" in sys.argv
    main(show_plots=not no_plot)
