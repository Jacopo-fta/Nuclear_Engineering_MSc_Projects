# SC_Project

Progetto per il dimensionamento e la simulazione elettromagnetica e termoidraulica di un solenoide superconduttore in REBCO da 15 T con cavo CICC a 6 slot.

## Dati principali
- Corrente operativa `I_op`: 50 kA
- Campo target `B_target`: 15 T
- Raggio interno `R_in`: 0.50 m
- Altezza massima `H_sol_max`: 1.50 m
- Ramp rate `dI/dt`: 200 A/s
- Temperatura ingresso elio `T_op`: 20 K
- Margine termico minimo: 5 K
- Elio supercritico a 5 bar, portata massima 15 g/s

## File principali
- `setupProject_nuovissima.py`: parametri di progetto, geometria del nastro e resistenze di contatto.
- `dimensionamento_CICC_nuovissima.py`: dimensionamento della sezione del cavo a 6 slot, calcolo di `tau_coupling` e salvataggio di `CICC_Geometry_nuovissima.mat`.
- `Step2_MagneticDesign_nuovissima.py`: scelta del numero di pancake e spire, calcolo campo 3D e matrice induttanze `L_dp`, salvataggio di `MagneticData_Final_nuovissima.mat`.
- `Step6_optimusPrime_nuovissima_c.py`: diagnostica perdite a 20 K, bisezione per la portata minima di elio e simulazione accoppiata finale.
- `main.py`: lancia i tre script in sequenza. Con `--no-plot` non apre le finestre dei grafici.

Gli altri file `.py` sono funzioni di supporto per Biot-Savart, induttanze, estrazione `Ic` e risoluzione del sistema lineare (`directSolve` e funzioni collegate).

## Librerie richieste
- `numpy`
- `scipy`
- `matplotlib`
- `CoolProp`

## Come eseguirlo
Dalla cartella del progetto:

```bash
python main.py
```

Senza aprire i grafici:

```bash
python main.py --no-plot
```

Oppure singolarmente nell'ordine:

```bash
python dimensionamento_CICC_nuovissima.py
python Step2_MagneticDesign_nuovissima.py
python Step6_optimusPrime_nuovissima_c.py
```
