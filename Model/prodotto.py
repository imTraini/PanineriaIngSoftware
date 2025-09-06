class Prodotto:
    def __init__(self, id=None, nome=None, descrizione=None, disponibile=True, ingredienti=None, prezzo=0.0):
        self.id = id
        self.nome = nome
        self.descrizione = descrizione
        self.disponibile = disponibile
        self.ingredienti = ingredienti if ingredienti is not None else []
        self.prezzo = float(prezzo)
        self.quantita = 1
        self.modificato = False
        self.ingredienti_originali = None

    def _get_filepath(self):
        import os
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Dati", "prodotti.pickle")

    def _load(self):
        import os, pickle
        file_path = self._get_filepath()
        if os.path.isfile(file_path):
            with open(file_path, 'rb') as f:
                return pickle.load(f)
        return []

    def _save(self, lista):
        import os, pickle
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


    def aggiungi_prodotto(self, nome, descrizione, disponibile, ingredienti, prezzo):
        nuovo_id = self.genera_id()
        self.id = nuovo_id
        self.nome = nome
        self.descrizione = descrizione
        self.disponibile = disponibile
        self.ingredienti = ingredienti
        self.prezzo = float(prezzo)

        lista_prodotti_salvata = self._load()
        lista_prodotti_salvata.append(self.get_info_prodotto())
        self._save(lista_prodotti_salvata)

    def aggiorna_prodotto(self, nome=None, descrizione=None, disponibile=None, ingredienti=None, prezzo=None):
        lista_prodotti_salvata = self._load()
        for prodotto in lista_prodotti_salvata:
            if prodotto["id"] == self.id:
                if nome:
                    prodotto["nome"] = nome
                    self.nome = nome
                if descrizione:
                    prodotto["descrizione"] = descrizione
                    self.descrizione = descrizione
                if disponibile is not None:
                    prodotto["disponibile"] = disponibile
                    self.disponibile = disponibile
                if ingredienti is not None:
                    # Se l'ingrediente è un oggetto, lo trasforma in dizionario
                    prodotto["ingredienti"] = [
                        ing.get_info_ingrediente() if hasattr(ing, "get_info_ingrediente") else ing
                        for ing in ingredienti
                    ]
                    self.ingredienti = ingredienti
                if prezzo is not None:
                    prodotto["prezzo"] = float(prezzo)
                    self.prezzo = float(prezzo)
                break
        self._save(lista_prodotti_salvata)

    def rimuovi_prodotto(self):
        lista_prodotti_salvata = self._load()
        for prodotto in lista_prodotti_salvata:
            if prodotto["id"] == self.id:
                lista_prodotti_salvata.remove(prodotto)
                break
        self._save(lista_prodotti_salvata)
        self.id = None
        self.nome = None
        self.descrizione = None
        self.disponibile = None
        self.ingredienti = None
        self.prezzo = None

    def get_info_prodotto(self):
        ingredienti_info = []
        for ing in self.ingredienti:
            if hasattr(ing, "get_info_ingrediente"):
                ingredienti_info.append(ing.get_info_ingrediente())
            else:
                ingredienti_info.append(ing)
        info = {
            "id": self.id,
            "nome": self.nome,
            "descrizione": self.descrizione,
            "disponibile": self.disponibile,
            "ingredienti": ingredienti_info,
            "prezzo": self.prezzo,
            "quantita": self.quantita,
            "modificato": self.modificato
        }
        if self.ingredienti_originali is not None:
            original = []
            for ing in self.ingredienti_originali:
                if hasattr(ing, "get_info_ingrediente"):
                    original.append(ing.get_info_ingrediente())
                else:
                    original.append(ing)
            info["ingredienti_originali"] = original
        return info

    def _from_dict(self, prodotto_dict):
        prod = Prodotto(
            id=prodotto_dict["id"],
            nome=prodotto_dict["nome"],
            descrizione=prodotto_dict["descrizione"],
            disponibile=prodotto_dict["disponibile"],
            ingredienti=prodotto_dict["ingredienti"],
            prezzo=prodotto_dict["prezzo"]
        )
        prod.quantita = prodotto_dict.get("quantita", 1)
        prod.modificato = prodotto_dict.get("modificato", False)
        prod.ingredienti_originali = prodotto_dict.get("ingredienti_originali", None)
        return prod


    def ricerca_prodotto_id(self, id):
        lista_prodotti_salvata = self._load()
        for prodotto_dict in lista_prodotti_salvata:
            if prodotto_dict["id"] == id:
                return self._from_dict(prodotto_dict)
        return None

    def leggi_tutti_i_prodotti(self):
        return self._load()
