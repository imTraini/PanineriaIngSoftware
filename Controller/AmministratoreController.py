from Model.amministratore import Amministratore
from Model.dipendente import Dipendente
from Model.bilancio import Bilancio
from datetime import date
import pickle

class AmministratoreController:
    def __init__(self):
        self.admin = Amministratore(0, "AdminDefault", "admin@example.com", 0, "Boss")
        self.lista_dipendenti = Dipendente.load_lista()
        self.lista_costi = []
        self.bilancio = Bilancio()

    # ----- Autenticazione -----
    def login(self, username, password):
        self.admin.login(username, password)

    def logout(self):
        self.admin.logout()

    def is_authenticated(self):
        """Controlla se l'amministratore è autenticato."""
        return self.admin._is_authenticated

    # ----- Gestione DIPENDENTI -----

    def get_next_id(self):
        if not self.lista_dipendenti:
            return 1
        else:
            max_id = max(d.id_dipendente for d in self.lista_dipendenti)
            return max_id + 1

    def aggiungi_dipendente(self, nome, contatti, ore_svolte, ruolo):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return None
        if self.get_dipendente(self.get_next_id()) is not None:
            print("Errore: ID già esistente (questo non dovrebbe succedere).")
            return None
        new_id = self.get_next_id()
        nuovo = Dipendente(new_id, nome, contatti, ore_svolte, ruolo)
        self.lista_dipendenti.append(nuovo)
        print(f"Dipendente '{nome}' aggiunto con successo con ID {new_id}.")
        self.salva_dipendenti_su_file()
        return nuovo


    def get_dipendente(self, id_dipendente):
        return next((d for d in self.lista_dipendenti if d.id_dipendente == id_dipendente), None)

    def visualizza_dipendenti(self):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return
        self.admin.visualizza_lista_dipendenti(self.lista_dipendenti)

    def aggiorna_dipendente(self, id_dipendente, **kwargs):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return
        dip = self.get_dipendente(id_dipendente)
        if dip:
            self.admin.modifica_dati_dipendente(dip, **kwargs)
            self.salva_dipendenti_su_file()  # Salva la lista aggiornata
            return dip
        else:
            print(f"Dipendente con ID {id_dipendente} non trovato.")
            return None

    def elimina_dipendente(self, id_dipendente):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return False
        dip = self.get_dipendente(id_dipendente)
        if dip:
            self.admin.elimina_dipendente(self.lista_dipendenti, dip)
            self.salva_dipendenti_su_file()  # Salva dopo l'eliminazione
            return True
        else:
            print(f"Dipendente con ID {id_dipendente} non trovato.")
            return False

    def salva_dipendenti_su_file(self):
        Dipendente.save_lista(self.lista_dipendenti)


    # ----- Gestione BUSTE PAGA -----
    def assegna_busta_paga(self, id_dipendente, id_busta, mensilita, stipendio):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return
        dip = self.get_dipendente(id_dipendente)
        if dip:
            self.admin.assegna_busta_paga(dip, id_busta, mensilita, stipendio)
        else:
            print(f"Dipendente con ID {id_dipendente} non trovato.")

    def visualizza_buste_paga(self, id_dipendente):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return
        dip = self.get_dipendente(id_dipendente)
        if dip:
            self.admin.visualizza_buste_paga_dipendente(dip)
        else:
            print(f"Dipendente con ID {id_dipendente} non trovato.")

    def elimina_busta_paga(self, id_dipendente, id_busta):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return
        dip = self.get_dipendente(id_dipendente)
        if dip:
            self.admin.elimina_busta_paga(dip, id_busta)
        else:
            print(f"Dipendente con ID {id_dipendente} non trovato.")

    # ----- Gestione COSTI FISSI -----
    def assegna_costo_fisso(self, id_costo, nome, importo, descrizione=""):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return
        self.admin.assegna_costo_fisso(self.lista_costi, id_costo, nome, importo, descrizione)

    def elimina_costo_fisso(self, id_costo):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return
        self.admin.elimina_costo_fisso(self.lista_costi, id_costo)

    # ----- Gestione BILANCIO -----
    def genera_e_visualizza_bilancio(self, data_inizio, data_fine):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login come Amministratore.")
            return
        self.admin.genera_e_visualizza_bilancio(self.bilancio, data_inizio, data_fine)
