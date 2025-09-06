import os
import pickle
from datetime import date
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))
FILE_PATH = os.path.join(PROJECT_ROOT, "Dati", "ordini.pickle")
class Ordine:
    def __init__(self, id=None, data=None, importo=0.0, pagamento=False, prodotti=None, stato=None, tavolo=None):
        self.id = id
        self.data = data if data is not None else date.today()
        self.importo = float(importo)
        self.pagamento = pagamento
        self.prodotti = prodotti if prodotti is not None else []
        self.stato = stato
        self.tavolo = tavolo

    def _get_filepath(self):
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Dati", "ordini.pickle")

    def _load(self):
        filepath = self._get_filepath()
        if os.path.isfile(filepath):
            with open(filepath, "rb") as f:
                return pickle.load(f)
        return []

    def _save(self, lista):
        filepath = self._get_filepath()
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "wb") as f:
            pickle.dump(lista, f)

    def aggiungi_ordine(self, id, data, importo, pagamento, prodotti, stato, tavolo):
        self.id = id
        self.data = data if data is not None else date.today()
        self.importo = float(importo)
        self.pagamento = pagamento
        self.prodotti = prodotti
        self.stato = stato
        self.tavolo = tavolo

        lista_ordini_salvata = self._load()
        lista_ordini_salvata.append(self.get_info_ordine())
        self._save(lista_ordini_salvata)

    def aggiorna_ordine(self, data=None, importo=None, pagamento=None, prodotti=None, stato=None, tavolo=None):
        lista_ordini_salvata = self._load()
        for ordine in lista_ordini_salvata:
            if ordine["id"] == self.id:
                if data is not None:
                    ordine["data"] = data
                    self.data = data
                if importo is not None:
                    ordine["importo"] = float(importo)
                    self.importo = float(importo)
                if pagamento is not None:
                    ordine["pagamento"] = pagamento
                    self.pagamento = pagamento
                if prodotti is not None:
                    ordine["prodotti"] = [prod.get_info_prodotto() if hasattr(prod, "get_info_prodotto") else prod for prod in prodotti]
                    self.prodotti = prodotti
                if stato is not None:
                    ordine["stato"] = stato
                    self.stato = stato
                if tavolo is not None:
                    ordine["tavolo"] = tavolo
                    self.tavolo = tavolo
                break
        self._save(lista_ordini_salvata)

    def rimuovi_ordine(self):
        lista_ordini_salvata = self._load()
        for ordine in lista_ordini_salvata:
            if ordine["id"] == self.id:
                lista_ordini_salvata.remove(ordine)
                break
        self._save(lista_ordini_salvata)
        self.id = None
        self.data = None
        self.importo = None
        self.pagamento = None
        self.prodotti = None
        self.stato = None
        self.tavolo = None
        del self

    def get_info_ordine(self):
        prodotti_info = []
        for prod in self.prodotti:
            if hasattr(prod, "get_info_prodotto"):
                prodotti_info.append(prod.get_info_prodotto())
            else:
                prodotti_info.append(prod)
        return {
            "id": self.id,
            "data": self.data,
            "importo": self.importo,
            "pagamento": self.pagamento,
            "prodotti": prodotti_info,
            "stato": self.stato,
            "tavolo": self.tavolo
        }

    def _from_dict(self, ordine_dict):
        return Ordine(
            id=ordine_dict["id"],
            data=ordine_dict["data"],
            importo=ordine_dict["importo"],
            pagamento=ordine_dict["pagamento"],
            prodotti=ordine_dict["prodotti"],
            stato=ordine_dict["stato"],
            tavolo=ordine_dict["tavolo"]
        )

    def ricerca_ordine_id(self, id):
        lista_ordini_salvata = self._load()
        for ordine_dict in lista_ordini_salvata:
            if ordine_dict["id"] == id:
                return self._from_dict(ordine_dict)
        return None

    def leggi_tutti_ordini(self):
        return self._load()
