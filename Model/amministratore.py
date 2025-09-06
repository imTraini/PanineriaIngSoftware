import os
from Model.dipendente import Dipendente
from Model.busta_paga import BustaPaga
from Model.bilancio import Bilancio
from Model.costo_fisso import CostoFisso

class Amministratore(Dipendente):
    _DEFAULT_USERNAME = "Nammi"
    _DEFAULT_PASSWORD = "Pammi"

    def __init__(self, id_dipendente, nome, contatti, ore_svolte, ruolo):
        super().__init__(id_dipendente, nome, contatti, ore_svolte, ruolo)
        self._is_authenticated = False

    def ruolo(self):
        return "Amministratore"

    def login(self, username, password):
        """Autentica l'amministratore con credenziali standard."""
        if username == self._DEFAULT_USERNAME and password == self._DEFAULT_PASSWORD:
            self._is_authenticated = True
            print(f"{self.nome} si è autenticato come Amministratore!")
        else:
            print("Credenziali non valide. Accesso negato.")

    def logout(self):
        """Disconnette l'amministratore."""
        self._is_authenticated = False
        print(f"{self.nome} si è disconnesso.")

    # ---- Gestione DIPENDENTI ----
    def visualizza_lista_dipendenti(self, lista_dipendenti):
        """Visualizza la lista di tutti i dipendenti."""
        print("\nLista Dipendenti:")
        for d in lista_dipendenti:
            dati = d.get_dati_personali()
            print(f"ID: {dati['id']}, Nome: {dati['nome']}, Contatti: {dati['contatti']}, "
                  f"Ore: {dati['ore_svolte']}, Ruolo: {dati['ruolo_dipendente']}")

    def modifica_dati_dipendente(self, dipendente, nuovo_nome=None, nuovo_contatti=None, nuove_ore=None, nuovo_ruolo=None):
        """Modifica i dati di un dipendente."""
        if nuovo_nome:
            dipendente.nome = nuovo_nome
        if nuovo_contatti:
            dipendente.contatti = nuovo_contatti
        if nuove_ore:
            dipendente.ore_svolte = nuove_ore
        if nuovo_ruolo:
            dipendente.ruolo_dipendente = nuovo_ruolo
        print(f"{self.nome} ha modificato i dati del dipendente ID {dipendente.id_dipendente}")

    def elimina_dipendente(self, lista_dipendenti, dipendente):
        """Elimina un dipendente dalla lista."""
        if dipendente in lista_dipendenti:
            lista_dipendenti.remove(dipendente)
            print(f"{self.nome} ha eliminato il dipendente ID {dipendente.id_dipendente}")
        else:
            print("Dipendente non trovato")

    # ---- Gestione BUSTE PAGA ----
    def assegna_busta_paga(self, dipendente, id_busta, mensilita, stipendio):
        nuova_busta = BustaPaga(id_busta, dipendente.nome, mensilita, stipendio)
        dipendente.buste_paga.append(nuova_busta)
        print(f"{self.nome} ha assegnato la busta paga per il mese {mensilita} al dipendente {dipendente.nome}")

    def visualizza_buste_paga_dipendente(self, dipendente):
        if not dipendente.buste_paga:
            print(f"{dipendente.nome} non ha buste paga registrate.")
            return
        print(f"\nBuste paga di {dipendente.nome}:")
        for busta in dipendente.buste_paga:
            info = busta.get_info_busta_paga()
            print(f"ID: {info['id']}, Mensilità: {info['mensilità']}, Stipendio: {info['stipendio']}")

    def elimina_busta_paga(self, dipendente, id_busta):
        for busta in dipendente.buste_paga:
            if busta.id_busta == id_busta:
                dipendente.buste_paga.remove(busta)
                print(f"{self.nome} ha eliminato la busta paga ID {id_busta} per {dipendente.nome}")
                return
        print(f"Busta paga ID {id_busta} non trovata per {dipendente.nome}")

    # ---- Gestione COSTI FISSI ----
    def assegna_costo_fisso(self, lista_costi, id_costo, nome, importo, descrizione=""):
        nuovo_costo = CostoFisso(id_costo, nome, importo, descrizione)
        lista_costi.append(nuovo_costo)
        print(f"{self.nome} ha aggiunto il costo fisso '{nome}' di {importo}. {descrizione}")

    def elimina_costo_fisso(self, lista_costi, id_costo):
        for costo in lista_costi:
            if costo.id_costo == id_costo:
                lista_costi.remove(costo)
                print(f"{self.nome} ha eliminato il costo fisso ID {id_costo}")
                return
        print(f"Costo fisso ID {id_costo} non trovato")

    # ---- Gestione BILANCIO ----
    def genera_e_visualizza_bilancio(self, bilancio: Bilancio, data_inizio, data_fine):
        totali = bilancio.calcola_totali_periodo(data_inizio, data_fine)
        print(f"\nBilancio per il periodo dal {data_inizio} al {data_fine}:")
        print(f"Totale Costi Fissi: €{totali['totale_costi_fissi']:.2f}")
        print(f"Totale Buste Paga: €{totali['totale_buste_paga']:.2f}")
        print(f"Totale Costi: €{totali['totale_costi']:.2f}")
        print(f"Totale Ricavi: €{totali['totale_ricavi']:.2f}")
        print(f"Risultato (Ricavi - Costi): €{totali['risultato']:.2f}")
