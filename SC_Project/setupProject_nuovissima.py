from types import SimpleNamespace
import numpy as np


class ProjectStruct(SimpleNamespace):
    # classe per accedere ai campi sia con punto che come dizionario
    def __getitem__(self, key):
        return getattr(self, key)

    def __setitem__(self, key, value):
        setattr(self, key, value)

    def keys(self):
        return self.__dict__.keys()

    def to_dict(self):
        return dict(self.__dict__)


def setupProject_nuovissima():
    # parametri globali di progetto
    p = ProjectStruct()

    # specifiche
    p.I_op = 50000.0        # corrente operativa [A]
    p.B_target = 15.0       # campo massimo sul conduttore [T]
    p.R_in = 0.50           # raggio interno solenoide [m]
    p.H_sol_max = 1.50      # altezza massima solenoide [m]
    p.dIdt = 200.0          # ramp rate [A/s]
    p.dT_margin = 5.0       # margine in temperatura richiesto [K]

    # materiali
    p.RRR_cu = 100.0        # RRR rame
    p.Tc_rebco = 92.0       # Tc REBCO [K]
    p.scaling_s = 2.0       # esponente (1-T/Tc)^s per Ic(T)

    # elio
    p.mdot_max = 15e-3      # [kg/s]
    p.T_in_min = 4.5        # [K]
    p.T_in_max = 50.0       # [K]
    p.p_in_min = 5e5        # [Pa]
    p.p_in_max = 20e5       # [Pa]

    # geometria nastro REBCO
    p.w_tape = 4e-3             # larghezza nastro [m]
    p.thick_sc_tape = 1e-6      # spessore ReBCO [m]
    p.thick_cu_tape = 40e-6     # spessore Cu nel nastro (20+20) [m]
    p.thick_hast = 50e-6        # substrato Hastelloy [m]
    p.thick_ag = 2e-6           # strato Ag [m]
    p.thick_tape = 0.1e-3       # spessore totale nastro [m]
    p.w_bridge_lab = 0.3e-3     # larghezza ponte laser in lab [m]
    p.n_filaments = 20          # numero filamenti

    # resistenze di contatto
    p.r_contact_JS2 = 1e-4      # termica conduttore/jacket [K*m^2/W]
    p.Rs_contact = 1.5e-9       # elettrica tra nastri [Ohm*m^2]

    # twist del cavo
    p.L_twist = 150e-3          # passo di twist [m]
    p.k_geom_twist = 2.0        # fattore geometrico Wilson

    # condizioni lab e esercizio
    p.T_lab = 77.0              # [K]
    p.T_op = 20.0               # [K]
    p.B_lab_no_magnet = 0.0     # [T]
    p.B_lab_with_magnet = 5.0   # [T]

    # parametri di sizing
    p.f_margin = 0.85           # vecchio limite frazione di carico
    p.f_load_design = 0.93      # frazione di carico target
    p.aniso_design_factor = 1.05

    p.mu0 = 4.0 * np.pi * 1e-7

    return p


if __name__ == "__main__":
    p = setupProject_nuovissima()
    print("Parametri progetto:")
    for k, v in p.to_dict().items():
        print(f"  {k}: {v}")
