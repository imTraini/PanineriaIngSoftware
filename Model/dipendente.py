import os
import pickle
from Model.ingrediente import Ingrediente
from Model.ordine import Ordine
from Model.prodotto import Prodotto

class Dipendente:
    _DEFAULT_USERNAME = "Ndip"
    _DEFAULT_PASSWORD = "Pdip"

    def __init__(self, id_dipendente, nome, contatti, ore_svolte, ruolo):
        self.id_dipendente = id_dipendente
        self.nome = nome
        self.contatti = contatti
        self.ore_svolte = ore_svolte
        self.ruolo_dipendente = ruolo
        self.buste_paga = []
        self._is_authenticated = False

    def ruolo(self):
        return "Dipendente"

    def login(self, username, password):
        if username == self._DEFAULT_USERNAME and password == self._DEFAULT_PASSWORD:
            self._is_authenticated = True
            print(f"{self.nome} si è autenticato come Dipendente!")
        else:
            print("Credenziali non valide.")

    def logout(self):
        self._is_authenticated = False
        print(f"{self.nome} ha effettuato il logout.")

    def get_dati_personali(self):
        return {
            "id": self.id_dipendente,
            "nome": self.nome,
            "contatti": self.contatti,
            "ore_svolte": self.ore_svolte,
            "ruolo_dipendente": self.ruolo_dipendente,
            "buste_paga": [bp.get_info_busta_paga() for bp in self.buste_paga]
        }


    def aggiorna_contatti(self, nuovi_contatti):
        self.contatti = nuovi_contatti
        print(f"{self.nome} ha aggiornato i contatti.")

    def aggiorna_ore_svolte(self, nuove_ore):
        self.ore_svolte = nuove_ore
        print(f"{self.nome} ha aggiornato le ore svolte a {nuove_ore}.")

    def aggiorna_ruolo(self, nuovo_ruolo):
        self.ruolo_dipendente = nuovo_ruolo
        print(f"{self.nome} ha aggiornato il ruolo a {nuovo_ruolo}.")

    def seleziona_ordine(self, lista_ordini, id_ordine):
        ordine = next((o for o in lista_ordini if o.id == id_ordine), None)
        if ordine:
            print(f"{self.nome} ha selezionato ordine ID {id_ordine}")
            return ordine
        else:
            print(f"Ordine ID {id_ordine} non trovato")
            return None

    def aggiungi_prodotto_a_ordine(self, ordine, prodotto, quantita):
        ordine.aggiungi_prodotto(prodotto, quantita)
        print(f"{self.nome} ha aggiunto prodotto {prodotto.nome} (x{quantita}) all'ordine {ordine.id}")

    def modifica_ingredienti_prodotto_in_ordine(self, ordine, prodotto,
                                                ingredienti_da_aggiungere=None,
                                                ingredienti_da_rimuovere=None):
        if ingredienti_da_aggiungere is None:
            ingredienti_da_aggiungere = []
        if ingredienti_da_rimuovere is None:
            ingredienti_da_rimuovere = []
        ordine.modifica_ingredienti_prodotto(prodotto, ingredienti_da_aggiungere, ingredienti_da_rimuovere)
        print(f"{self.nome} ha modificato ingredienti del prodotto {prodotto.nome} nell'ordine {ordine.id}")

    def aggiorna_condizione_ordine(self, ordine, nuova_condizione):
        ordine.stato = nuova_condizione
        print(f"{self.nome} ha aggiornato lo stato dell'ordine {ordine.id} a '{nuova_condizione}'")

    def modifica_ordine(self, ordine, nuovi_prodotti=None, nuova_data=None):
        if nuovi_prodotti:
            ordine.prodotti = nuovi_prodotti
        if nuova_data:
            ordine.data = nuova_data
        print(f"{self.nome} ha modificato l'ordine {ordine.id}")

    def elimina_ordine(self, lista_ordini, ordine):
        if ordine in lista_ordini:
            lista_ordini.remove(ordine)
            print(f"{self.nome} ha eliminato l'ordine {ordine.id}")
        else:
            print("Ordine non trovato")

    def crea_prodotto(self, id_prodotto, nome_prodotto, prezzo, ingredienti):
        nuovo_prodotto = Prodotto(id_prodotto, nome_prodotto, "", True, ingredienti, prezzo)
        print(f"{self.nome} ha creato il prodotto {nome_prodotto}")
        return nuovo_prodotto

    def modifica_prodotto(self, prodotto, nuovo_nome=None, nuovo_prezzo=None, nuovi_ingredienti=None):
        if nuovo_nome:
            prodotto.nome = nuovo_nome
        if nuovo_prezzo is not None:
            prodotto.prezzo = nuovo_prezzo
        if nuovi_ingredienti is not None:
            prodotto.ingredienti = nuovi_ingredienti
        print(f"{self.nome} ha modificato il prodotto {prodotto.nome}")

    def elimina_prodotto(self, lista_prodotti, prodotto):
        if prodotto in lista_prodotti:
            lista_prodotti.remove(prodotto)
            print(f"{self.nome} ha eliminato il prodotto {prodotto.nome}")
        else:
            print("Prodotto non trovato")

    def associa_ingredienti_a_prodotto(self, prodotto, nuovi_ingredienti):
        prodotto.ingredienti.extend(nuovi_ingredienti)
        print(f"{self.nome} ha associato nuovi ingredienti a {prodotto.nome}")

    def crea_ingrediente(self, id_ingrediente, nome_ingrediente, quantita_disponibile):
        nuovo_ingrediente = Ingrediente(id_ingrediente, nome_ingrediente, None, None, quantita_disponibile)
        print(f"{self.nome} ha creato l'ingrediente {nome_ingrediente}")
        return nuovo_ingrediente

    def modifica_ingrediente(self, ingrediente, nuovo_nome=None, nuova_quantita=None):
        if nuovo_nome:
            ingrediente.nome = nuovo_nome
        if nuova_quantita is not None:
            ingrediente.quantita = nuova_quantita
        print(f"{self.nome} ha modificato l'ingrediente {ingrediente.nome}")

    def elimina_ingrediente(self, lista_ingredienti, ingrediente):
        if ingrediente in lista_ingredienti:
            lista_ingredienti.remove(ingrediente)
            print(f"{self.nome} ha eliminato l'ingrediente {ingrediente.nome}")
        else:
            print("Ingrediente non trovato")

    @staticmethod
    def _get_filepath():
        return os.path.join(os.path.dirname(__file__), "..", "Dati", "dipendenti.pickle")

    @classmethod
    def load_lista(cls):
        file_path = cls._get_filepath()
        if os.path.isfile(file_path):
            with open(file_path, 'rb') as f:
                lista = pickle.load(f)
            return lista
        else:
            return []

    @classmethod
    def save_lista(cls, lista):
        file_path = cls._get_filepath()
        directory = os.path.dirname(file_path)
        if not os.path.exists(directory):
            os.makedirs(directory)
        with open(file_path, 'wb') as f:
            pickle.dump(lista, f)
