from Model.dipendente import Dipendente

class DipendenteController:
    def __init__(self):
        self.lista_dipendenti = []
        self.dipendente_corrente = None

    # ----- Autenticazione -----
    def login(self, id_dipendente, username, password):
        dip = self.get_dipendente(id_dipendente)
        if not dip:
            print(f"Dipendente con ID {id_dipendente} non trovato.")
            return False
        dip.login(username, password)
        if dip._is_authenticated:
            self.dipendente_corrente = dip
            return True
        return False

    def logout(self):
        if self.dipendente_corrente:
            self.dipendente_corrente.logout()
            self.dipendente_corrente = None
        else:
            print("Nessun dipendente autenticato.")

    def is_authenticated(self):
        return self.dipendente_corrente is not None and self.dipendente_corrente._is_authenticated

    # ----- CRUD Dipendenti -----
    def crea_dipendente(self, id_dipendente, nome, contatti, ore_svolte, ruolo):
        if self.get_dipendente(id_dipendente):
            print(f"Errore: Esiste già un dipendente con ID {id_dipendente}.")
            return None
        nuovo_dipendente = Dipendente(id_dipendente, nome, contatti, ore_svolte, ruolo)
        self.lista_dipendenti.append(nuovo_dipendente)
        print(f"Dipendente '{nome}' creato con successo!")
        return nuovo_dipendente

    def get_dipendente(self, id_dipendente):
        return next((d for d in self.lista_dipendenti if d.id_dipendente == id_dipendente), None)

    def aggiorna_dipendente(self, id_dipendente, **kwargs):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login.")
            return None
        dip = self.get_dipendente(id_dipendente)
        if not dip:
            print(f"Dipendente con ID {id_dipendente} non trovato!")
            return None
        if "nome" in kwargs:
            dip.nome = kwargs["nome"]
        if "contatti" in kwargs:
            dip.contatti = kwargs["contatti"]
        if "ore_svolte" in kwargs:
            dip.ore_svolte = kwargs["ore_svolte"]
        if "ruolo" in kwargs:
            dip.ruolo_dipendente = kwargs["ruolo"]
        print(f"Dipendente con ID {id_dipendente} aggiornato.")
        return dip

    def elimina_dipendente(self, id_dipendente):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login.")
            return False
        dip = self.get_dipendente(id_dipendente)
        if dip:
            self.lista_dipendenti.remove(dip)
            print(f"Dipendente con ID {id_dipendente} eliminato.")
            return True
        else:
            print(f"Dipendente con ID {id_dipendente} non trovato.")
            return False

    def lista_tutti_dipendenti(self):
        if not self.is_authenticated():
            print("Accesso negato! Effettua il login.")
            return []
        if not self.lista_dipendenti:
            print("Nessun dipendente presente.")
        else:
            print("\nElenco Dipendenti:")
            for dip in self.lista_dipendenti:
                print(dip.get_dati_personali())
        return self.lista_dipendenti
