import os
import pickle

class Ingrediente:
    def __init__(self, id=None, nome=None, descrizione=None, allergeni=None, quantita=0):
        self.id = id
        self.nome = nome
        self.descrizione = descrizione
        self.allergeni = allergeni
        self.quantita = int(quantita)

    def _get_filepath(self):
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Dati", "ingredienti.pickle")

    def _load(self):
        file_path = self._get_filepath()
        if os.path.isfile(file_path):
            with open(file_path, 'rb') as f:
                return pickle.load(f)
        return []

    def _save(self, lista):
        file_path = self._get_filepath()
        dir_path = os.path.dirname(file_path)
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
        with open(file_path, 'wb') as f:
            pickle.dump(lista, f)

    def genera_id(self):
        """Genera l'id automatico: se la lista è vuota restituisce 1, altrimenti il massimo id + 1."""
        lista = self._load()
        if not lista:
            return 1
        max_id = max(item["id"] for item in lista)
        return max_id + 1


    def aggiungi_ingrediente(self, nome, descrizione, allergeni, quantita):
        # Genera automaticamente l'id
        self.id = self.genera_id()
        self.nome = nome
        self.descrizione = descrizione
        self.allergeni = allergeni
        self.quantita = int(quantita)

        lista_ingredienti_salvata = self._load()
        lista_ingredienti_salvata.append(self.get_info_ingrediente())
        self._save(lista_ingredienti_salvata)

    def aggiorna_ingrediente(self, nome=None, descrizione=None, allergeni=None, quantita=None):
        lista_ingredienti_salvata = self._load()
        for ingrediente in lista_ingredienti_salvata:
            if ingrediente["id"] == self.id:
                if nome:
                    ingrediente["nome"] = nome
                    self.nome = nome
                if descrizione:
                    ingrediente["descrizione"] = descrizione
                    self.descrizione = descrizione
                if allergeni:
                    ingrediente["allergeni"] = allergeni
                    self.allergeni = allergeni
                if quantita is not None:
                    ingrediente["quantita"] = int(quantita)
                    self.quantita = int(quantita)
                break
        self._save(lista_ingredienti_salvata)

    def rimuovi_ingrediente(self):
        lista_ingredienti_salvata = self._load()
        for ingrediente in lista_ingredienti_salvata:
            if ingrediente["id"] == self.id:
                lista_ingredienti_salvata.remove(ingrediente)
                break
        self._save(lista_ingredienti_salvata)
        # Pulizia degli attributi
        self.id = None
        self.nome = None
        self.descrizione = None
        self.allergeni = None
        self.quantita = None

    def get_info_ingrediente(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "descrizione": self.descrizione,
            "allergeni": self.allergeni,
            "quantita": self.quantita
        }

    def _from_dict(self, ingrediente_dict):
        return Ingrediente(
            ingrediente_dict["id"],
            ingrediente_dict["nome"],
            ingrediente_dict["descrizione"],
            ingrediente_dict["allergeni"],
            ingrediente_dict["quantita"]
        )


    def ricerca_ingrediente_id(self, id):
        lista_ingredienti_salvata = self._load()
        for ingrediente_dict in lista_ingredienti_salvata:
            if ingrediente_dict["id"] == id:
                return self._from_dict(ingrediente_dict)
        return None

    def ricerca_ingrediente_nome(self, nome):
        lista_ingredienti_salvata = self._load()
        for ingrediente_dict in lista_ingredienti_salvata:
            if ingrediente_dict["nome"] == nome:
                return self._from_dict(ingrediente_dict)
        return None

    def leggi_tutti_gli_ingredienti(self):
        return self._load()


    def get_quantita(self, id):
        """
        Restituisce la quantità corrente dell'ingrediente specificato dall'id.
        Se l'ingrediente non esiste, ritorna 0.
        """
        ing = self.ricerca_ingrediente_id(id)
        return ing.quantita if ing is not None else 0

    def modifica_disponibilita(self, ingredienti_da_scalare: dict):
        lista_ingredienti_salvata = self._load()
        for ingrediente in lista_ingredienti_salvata:
            id_ingrediente = ingrediente["id"]
            if id_ingrediente in ingredienti_da_scalare:
                nuova_quantita = int(ingrediente["quantita"]) - int(ingredienti_da_scalare[id_ingrediente])
                if nuova_quantita < 0:
                    print(f"La quantità dell'ingrediente {ingrediente['nome']} è finita!")
                    nuova_quantita = 0
                ingrediente["quantita"] = nuova_quantita
        self._save(lista_ingredienti_salvata)
