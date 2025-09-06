import os
import pickle
from datetime import date, timedelta
from Model.dipendente import Dipendente
from Model.busta_paga import BustaPaga

def populate_dipendenti():
    # Creazione di 6 dipendenti con dati di esempio
    dipendenti = [
        Dipendente(1, "Mario Rossi", "mario.rossi@example.com", 40, "Operaio"),
        Dipendente(2, "Luca Bianchi", "luca.bianchi@example.com", 38, "Cuoco"),
        Dipendente(3, "Anna Verdi", "anna.verdi@example.com", 42, "Cassiere"),
        Dipendente(4, "Giulia Neri", "giulia.neri@example.com", 36, "Responsabile"),
        Dipendente(5, "Francesco Gialli", "francesco.gialli@example.com", 40, "Magazziniere"),
        Dipendente(6, "Elisa Blu", "elisa.blu@example.com", 35, "Cameriera")
    ]

    # Salva la lista dei dipendenti nel file pickle
    Dipendente.save_lista(dipendenti)
    print("Dipendenti popolati e salvati nel file pickle.")
    return dipendenti

def populate_buste_paga(dipendenti):
    # Imposta il percorso per il file bustepaga.pickle nella cartella Dati
    base_dir = os.path.join(os.path.dirname(__file__), "Dati")
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)
    filepath = os.path.join(base_dir, "bustepaga.pickle")

    # Inizializza la lista delle buste paga
    buste = []
    id_counter = 1

    # Per ogni dipendente, creiamo 3 buste paga in mesi consecutivi a partire da gennaio 2023
    for dip in dipendenti:
        for i in range(3):
            mese = 1 + i  # gennaio, febbraio, marzo
            bp = BustaPaga(id_counter, dip, date(2023, mese, 1), 1000.0 + id_counter * 10)
            buste.append(bp.get_info_busta_paga())
            id_counter += 1

    # Salva la lista completa delle buste paga
    with open(filepath, 'wb') as f:
        pickle.dump(buste, f)
    print("Buste paga popolate e salvate nel file pickle.")

if __name__ == "__main__":
    dipendenti = populate_dipendenti()
    populate_buste_paga(dipendenti)
    print("Popolamento completato!")
