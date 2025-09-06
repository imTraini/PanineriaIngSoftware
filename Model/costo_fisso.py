import os
import pickle
from datetime import date

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))
DATA_DIR = os.path.join(PROJECT_ROOT, "Dati")
FILE_PATH = os.path.join(DATA_DIR, "costifissi.pickle")

class CostoFisso:
    def __init__(self, id_costo: int = None, nome: str = "", importo: float = 0.0, descrizione: str = "", data: date = None):
        self.id_costo = id_costo
        self.nome = nome
        self.importo = importo
        self.descrizione = descrizione
        self.data = data if data is not None else date.today()

    def __str__(self):
        return (f"[ID: {self.id_costo}] Costo Fisso: {self.nome} - €{self.importo:.2f}\n"
                f"Descrizione: {self.descrizione}\n"
                f"Data: {self.data.strftime('%d/%m/%Y')}")

    def get_info_costo_fisso(self):
        return {
            "id": self.id_costo,
            "nome": self.nome,
            "importo": self.importo,
            "descrizione": self.descrizione,
            "data": self.data,
        }

    def _load(self):
        if os.path.isfile(FILE_PATH):
            try:
                with open(FILE_PATH, 'rb') as f:
                    return pickle.load(f)
            except EOFError:
                return []
        return []

    def _save(self, lista):
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)
        with open(FILE_PATH, 'wb') as f:
            pickle.dump(lista, f)

    def get_next_id(self):
        lista = self._load()
        if not lista:
            return 1
        else:
            max_id = max(record["id"] for record in lista)
            return max_id + 1

    def aggiungi_costo_fisso(self, nome, importo, descrizione="", data: date = None):
        self.id_costo = self.get_next_id()
        self.nome = nome
        self.importo = importo
        self.descrizione = descrizione
        self.data = data if data is not None else date.today()

        lista_costi_salvata = self._load()
        lista_costi_salvata.append(self.get_info_costo_fisso())
        self._save(lista_costi_salvata)
