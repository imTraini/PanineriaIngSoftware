import os
import pickle
from unittest import TestCase
from Model.prodotto import Prodotto


class TestAggiuntaProdotto(TestCase):

    def _ottieni_ultimo_id(self):
        lista_prodotti = []
        path = os.path.join(os.path.dirname(__file__), '..', 'Dati', 'prodotti.pickle')
        path = os.path.abspath(path)

        if os.path.isfile(path):
            with open(path, 'rb') as f:
                lista_prodotti = pickle.load(f)
        if len(lista_prodotti) > 0:
            return max([p['id'] for p in lista_prodotti])
        else:
            return 0

    def test_aggiunta_prodotto(self):
        id_nuovo = self._ottieni_ultimo_id() + 1

        prodotto = Prodotto()
        prodotto.aggiungi_prodotto("TestProd", "Prodotto di test", True, ["acqua", "farina"], 9.99)
        info = prodotto.get_info_prodotto()

        path = os.path.join(os.path.dirname(__file__), '..', 'Dati', 'prodotti.pickle')
        path = os.path.abspath(path)

        with open(path, 'rb') as f:
            lista_prodotti = pickle.load(f)

        ids_presenti = [p["id"] for p in lista_prodotti]
        self.assertIn(info["id"], ids_presenti)
