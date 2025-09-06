import os
import pickle
from datetime import date
from Model.dipendente import Dipendente

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))
FILE_PATH = os.path.join(PROJECT_ROOT, "Dati", "bustepaga.pickle")

class BustaPaga:
    def __init__(self, id_busta: int, dipendente: Dipendente, mensilita: date, stipendio: float):
        self.id_busta = id_busta
        self.dipendente = dipendente
        self.mensilita = mensilita
        self.stipendio = stipendio

    def __str__(self):
        return (f"[ID: {self.id_busta}] Busta Paga di {self.dipendente.nome} - "
                f"Mensilità: {self.mensilita.strftime('%B %Y')} - "
                f"Stipendio: €{self.stipendio:.2f}")

    def get_info_busta_paga(self):
        return {
            "id": self.id_busta,
            "dipendente": {
                "id": self.dipendente.id_dipendente,
                "nome": self.dipendente.nome
            },
            "mensilità": self.mensilita,
            "stipendio": self.stipendio,
        }

    def _load(self):
        if os.path.isfile(FILE_PATH):
            with open(FILE_PATH, 'rb') as f:
                try:
                    return pickle.load(f)
                except EOFError:
                    return []
        return []

    def _save(self, lista):
        directory = os.path.dirname(FILE_PATH)
        if not os.path.exists(directory):
            os.makedirs(directory)
        with open(FILE_PATH, 'wb') as f:
            pickle.dump(lista, f)

    def aggiungi_busta_paga(self, id_busta: int, dipendente: Dipendente, mensilita: date, stipendio: float):
        self.id_busta = id_busta
        self.dipendente = dipendente
        self.mensilita = mensilita
        self.stipendio = stipendio

        lista = self._load()
        lista.append(self.get_info_busta_paga())
        self._save(lista)

    @staticmethod
    def get_buste_per_dipendente(dipendente: Dipendente):
        bp = BustaPaga(None, None, None, None)
        lista = bp._load()
        return [record for record in lista if record["dipendente"]["id"] == dipendente.id_dipendente]
