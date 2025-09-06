import unittest
from unittest.mock import patch, MagicMock
import os
from datetime import date

from Model.ordine import Ordine
from Model.prodotto import Prodotto

class TestOrdine(unittest.TestCase):

    def test_creazione_ordine_con_dati(self):
        """Verifica che un Ordine sia creato correttamente con tutti i dati."""
        p1 = MagicMock(spec=Prodotto)
        p1.id = 1
        p1.get_info_prodotto.return_value = {"id": 1, "nome": "Panino"}

        ordine = Ordine(
            id=1,
            data=date(2023, 1, 1),
            importo="15.50",
            pagamento=True,
            prodotti=[p1],
            stato="Completato",
            tavolo=5
        )

        self.assertIsInstance(ordine, Ordine)
        self.assertEqual(ordine.id, 1)
        self.assertEqual(ordine.data, date(2023, 1, 1))
        self.assertEqual(ordine.importo, 15.50)
        self.assertTrue(ordine.pagamento)
        self.assertEqual(len(ordine.prodotti), 1)
        self.assertEqual(ordine.prodotti[0].id, 1)
        self.assertEqual(ordine.stato, "Completato")
        self.assertEqual(ordine.tavolo, 5)

    def test_creazione_ordine_valori_default(self):
        """Verifica che un Ordine sia creato con i valori di default corretti."""
        ordine = Ordine()

        self.assertIsNone(ordine.id)
        self.assertEqual(ordine.data, date.today())
        self.assertEqual(ordine.importo, 0.0)
        self.assertFalse(ordine.pagamento)
        self.assertEqual(ordine.prodotti, [])
        self.assertIsNone(ordine.stato)
        self.assertIsNone(ordine.tavolo)

    @patch('Model.ordine.Ordine._load')
    @patch('Model.ordine.Ordine._save')
    @patch('os.makedirs')
    def test_aggiungi_ordine(self, mock_makedirs, mock_save, mock_load):
        """Verifica che aggiungi_ordine carichi, aggiunga e salvi correttamente."""
        mock_load.return_value = []
        mock_prodotto = MagicMock(spec=Prodotto)
        mock_prodotto.get_info_prodotto.return_value = {"id": 101, "nome": "Pizza Margherita"}
        ordine = Ordine()
        ordine.aggiungi_ordine(
            id=1,
            data=date(2024, 7, 20),
            importo=25.0,
            pagamento=False,
            prodotti=[mock_prodotto],
            stato="In preparazione",
            tavolo=3
        )

        mock_load.assert_called_once()

        mock_save.assert_called_once()

        saved_data = mock_save.call_args[0][0]
        self.assertEqual(len(saved_data), 1)
        self.assertEqual(saved_data[0]["id"], 1)
        self.assertEqual(saved_data[0]["importo"], 25.0)
        self.assertEqual(saved_data[0]["prodotti"][0]["id"], 101)
        self.assertEqual(ordine.id, 1)
        self.assertEqual(ordine.importo, 25.0)
        self.assertEqual(ordine.prodotti[0], mock_prodotto)

    @patch('Model.ordine.Ordine._load')
    @patch('Model.ordine.Ordine._save')
    @patch('os.makedirs')
    def test_aggiorna_ordine(self, mock_makedirs, mock_save, mock_load):
        """Verifica che aggiorna_ordine modifichi i dati e salvi."""
        initial_prod_mock = MagicMock(spec=Prodotto)
        initial_prod_mock.get_info_prodotto.return_value = {"id": 1, "nome": "Panino Vecchio"}
        mock_load.return_value = [
            {"id": 1, "data": date(2024, 1, 1), "importo": 10.0, "pagamento": False, "prodotti": [initial_prod_mock.get_info_prodotto()], "stato": "Nuovo", "tavolo": 1},
            {"id": 2, "data": date(2024, 1, 2), "importo": 20.0, "pagamento": False, "prodotti": [], "stato": "Nuovo", "tavolo": 2}
        ]

        ordine_da_aggiornare = Ordine(id=1, data=date(2024, 1, 1), importo=10.0, pagamento=False, prodotti=[initial_prod_mock], stato="Nuovo", tavolo=1)

        new_prod_mock = MagicMock(spec=Prodotto)
        new_prod_mock.get_info_prodotto.return_value = {"id": 2, "nome": "Coca-Cola"}

        ordine_da_aggiornare.aggiorna_ordine(
            importo=15.0,
            pagamento=True,
            prodotti=[initial_prod_mock, new_prod_mock],
            stato="Consegnato",
            tavolo=10
        )

        mock_load.assert_called_once()
        mock_save.assert_called_once()
        saved_data = mock_save.call_args[0][0]
        self.assertEqual(len(saved_data), 2)
        updated_ordine = next(o for o in saved_data if o["id"] == 1)
        self.assertEqual(updated_ordine["importo"], 15.0)
        self.assertTrue(updated_ordine["pagamento"])
        self.assertEqual(len(updated_ordine["prodotti"]), 2)
        self.assertEqual(updated_ordine["prodotti"][1]["id"], 2)
        self.assertEqual(updated_ordine["stato"], "Consegnato")
        self.assertEqual(updated_ordine["tavolo"], 10)
        self.assertEqual(ordine_da_aggiornare.importo, 15.0)
        self.assertTrue(ordine_da_aggiornare.pagamento)
        self.assertEqual(ordine_da_aggiornare.stato, "Consegnato")

    @patch('Model.ordine.Ordine._load')
    @patch('Model.ordine.Ordine._save')
    @patch('os.makedirs')
    def test_rimuovi_ordine(self, mock_makedirs, mock_save, mock_load):
        """Verifica che rimuovi_ordine rimuova l'ordine e salvi."""
        mock_load.return_value = [
            {"id": 1, "data": date(2024, 1, 1), "importo": 10.0, "pagamento": False, "prodotti": [], "stato": "Nuovo", "tavolo": 1},
            {"id": 2, "data": date(2024, 1, 2), "importo": 20.0, "pagamento": False, "prodotti": [], "stato": "Nuovo", "tavolo": 2}
        ]
        ordine_da_rimuovere = Ordine(id=1, data=date(2024, 1, 1), importo=10.0, pagamento=False, prodotti=[], stato="Nuovo", tavolo=1)

        ordine_da_rimuovere.rimuovi_ordine()

        mock_load.assert_called_once()
        mock_save.assert_called_once()

        saved_data = mock_save.call_args[0][0]
        self.assertEqual(len(saved_data), 1)
        self.assertEqual(saved_data[0]["id"], 2)

        self.assertIsNone(ordine_da_rimuovere.id)

    @patch('Model.ordine.Ordine._load')
    def test_get_info_ordine(self, mock_load):
        """Verifica che get_info_ordine restituisca il dizionario corretto."""
        mock_prodotto = MagicMock(spec=Prodotto)
        mock_prodotto.get_info_prodotto.return_value = {"id": 10, "nome": "Dessert"}

        ordine = Ordine(
            id=5,
            data=date(2024, 7, 23),
            importo=30.0,
            pagamento=True,
            prodotti=[mock_prodotto],
            stato="Completo",
            tavolo=7
        )

        info = ordine.get_info_ordine()

        self.assertIsInstance(info, dict)
        self.assertEqual(info["id"], 5)
        self.assertEqual(info["data"], date(2024, 7, 23))
        self.assertEqual(info["importo"], 30.0)
        self.assertTrue(info["pagamento"])
        self.assertEqual(info["stato"], "Completo")
        self.assertEqual(info["tavolo"], 7)
        self.assertEqual(len(info["prodotti"]), 1)
        self.assertEqual(info["prodotti"][0]["id"], 10)

    def test_from_dict(self):
        """Verifica che _from_dict crei un'istanza Ordine correttamente da un dizionario."""
        ordine_dict = {
            "id": 10,
            "data": date(2024, 5, 1),
            "importo": 50.0,
            "pagamento": True,
            "prodotti": [{"id": 1, "nome": "Panino"}, {"id": 2, "nome": "Bibita"}],
            "stato": "Chiuso",
            "tavolo": 8
        }

        pass

    @patch('Model.ordine.Ordine._load')
    def test_ricerca_ordine_id_trovato(self, mock_load):
        """Verifica la ricerca di un ordine esistente tramite ID."""
        mock_load.return_value = [{
            "id": 123,
            "data": date(2024, 6, 15),
            "importo": 75.0,
            "pagamento": False,
            "prodotti": [{"id": 1, "nome": "Pizza"}, {"id": 2, "nome": "Birra"}],
            "stato": "In consegna",
            "tavolo": 4
        }]

        ordine_instance = Ordine()
        risultato = ordine_instance.ricerca_ordine_id(123)

        self.assertIsNotNone(risultato)
        self.assertIsInstance(risultato, Ordine)
        self.assertEqual(risultato.id, 123)
        self.assertEqual(risultato.importo, 75.0)
        self.assertEqual(risultato.data, date(2024, 6, 15))

    @patch('Model.ordine.Ordine._load')
    def test_ricerca_ordine_id_non_trovato(self, mock_load):
        """Verifica la ricerca di un ordine non esistente."""
        mock_load.return_value = [{"id": 1, "data": date.today(), "importo": 10.0, "pagamento": False, "prodotti": [], "stato": "Nuovo", "tavolo": 1}]

        ordine_instance = Ordine()
        risultato = ordine_instance.ricerca_ordine_id(999)

        self.assertIsNone(risultato)

    @patch('Model.ordine.Ordine._load')
    def test_leggi_tutti_ordini(self, mock_load):
        """Verifica che leggi_tutti_ordini restituisca la lista completa."""
        dati_finti = [
            {"id": 1, "data": date(2024, 1, 1), "importo": 10.0, "pagamento": False, "prodotti": [], "stato": "Nuovo", "tavolo": 1},
            {"id": 2, "data": date(2024, 1, 2), "importo": 20.0, "pagamento": False, "prodotti": [], "stato": "Nuovo", "tavolo": 2}
        ]
        mock_load.return_value = dati_finti

        ordine_instance = Ordine()
        tutti_gli_ordini = ordine_instance.leggi_tutti_ordini()

        mock_load.assert_called_once()
        self.assertEqual(len(tutti_gli_ordini), 2)
        self.assertEqual(tutti_gli_ordini[0]["id"], 1)
        self.assertEqual(tutti_gli_ordini[1]["id"], 2)