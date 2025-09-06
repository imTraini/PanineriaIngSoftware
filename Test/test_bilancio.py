import unittest
from unittest.mock import MagicMock
from datetime import date

from Model.bilancio import Bilancio
from Model.costo_fisso import CostoFisso
from Model.busta_paga import BustaPaga
from Model.ordine import Ordine

class TestBilancio(unittest.TestCase):

    def setUp(self):
        """Prepara un'istanza di Bilancio e mock di oggetti correlati prima di ogni test."""
        self.bilancio = Bilancio()

        self.mock_costo_fisso_1 = MagicMock(spec=CostoFisso)
        self.mock_costo_fisso_1.data = date(2024, 1, 15)
        self.mock_costo_fisso_1.importo = 100.0

        self.mock_costo_fisso_2 = MagicMock(spec=CostoFisso)
        self.mock_costo_fisso_2.data = date(2024, 2, 10)
        self.mock_costo_fisso_2.importo = 50.0

        self.mock_costo_fisso_out_of_period = MagicMock(spec=CostoFisso)
        self.mock_costo_fisso_out_of_period.data = date(2023, 12, 1)
        self.mock_costo_fisso_out_of_period.importo = 200.0

        self.mock_busta_paga_1 = MagicMock(spec=BustaPaga)
        self.mock_busta_paga_1.mensilita = date(2024, 1, 1)
        self.mock_busta_paga_1.stipendio = 1500.0

        self.mock_busta_paga_2 = MagicMock(spec=BustaPaga)
        self.mock_busta_paga_2.mensilita = date(2024, 2, 1)
        self.mock_busta_paga_2.stipendio = 1200.0

        self.mock_busta_paga_out_of_period = MagicMock(spec=BustaPaga)
        self.mock_busta_paga_out_of_period.mensilita = date(2023, 11, 1)
        self.mock_busta_paga_out_of_period.stipendio = 1000.0

        self.mock_ordine_1 = MagicMock(spec=Ordine)
        self.mock_ordine_1.data = date(2024, 1, 20)
        self.mock_ordine_1.importo = 30.0

        self.mock_ordine_2 = MagicMock(spec=Ordine)
        self.mock_ordine_2.data = date(2024, 2, 5)
        self.mock_ordine_2.importo = 70.0

        self.mock_ordine_out_of_period = MagicMock(spec=Ordine)
        self.mock_ordine_out_of_period.data = date(2023, 10, 25)
        self.mock_ordine_out_of_period.importo = 10.0

    def test_init(self):
        """Verifica che il Bilancio sia inizializzato correttamente."""
        self.assertIsInstance(self.bilancio.costi_fissi, list)
        self.assertEqual(len(self.bilancio.costi_fissi), 0)
        self.assertIsInstance(self.bilancio.buste_paga, list)
        self.assertEqual(len(self.bilancio.buste_paga), 0)
        self.assertIsInstance(self.bilancio.ordini, list)
        self.assertEqual(len(self.bilancio.ordini), 0)
        self.assertEqual(self.bilancio.totale_ricavi, 0.0)

    def test_aggiungi_costo_fisso(self):
        """Verifica l'aggiunta di un costo fisso."""
        self.bilancio.aggiungi_costo_fisso(self.mock_costo_fisso_1)
        self.assertEqual(len(self.bilancio.costi_fissi), 1)
        self.assertEqual(self.bilancio.costi_fissi[0], self.mock_costo_fisso_1)

    def test_aggiungi_busta_paga(self):
        """Verifica l'aggiunta di una busta paga."""
        self.bilancio.aggiungi_busta_paga(self.mock_busta_paga_1)
        self.assertEqual(len(self.bilancio.buste_paga), 1)
        self.assertEqual(self.bilancio.buste_paga[0], self.mock_busta_paga_1)

    def test_aggiungi_ordine(self):
        """Verifica l'aggiunta di un ordine."""
        self.bilancio.aggiungi_ordine(self.mock_ordine_1)
        self.assertEqual(len(self.bilancio.ordini), 1)
        self.assertEqual(self.bilancio.ordini[0], self.mock_ordine_1)
    def test_calcola_totali_periodo_base(self):
        """Verifica il calcolo dei totali per un periodo con dati validi."""
        self.bilancio.aggiungi_costo_fisso(self.mock_costo_fisso_1)
        self.bilancio.aggiungi_costo_fisso(self.mock_costo_fisso_2)
        self.bilancio.aggiungi_busta_paga(self.mock_busta_paga_1)
        self.bilancio.aggiungi_busta_paga(self.mock_busta_paga_2)
        self.bilancio.aggiungi_ordine(self.mock_ordine_1)
        self.bilancio.aggiungi_ordine(self.mock_ordine_2)

        self.bilancio.aggiungi_costo_fisso(self.mock_costo_fisso_out_of_period)
        self.bilancio.aggiungi_busta_paga(self.mock_busta_paga_out_of_period)
        self.bilancio.aggiungi_ordine(self.mock_ordine_out_of_period)

        inizio_periodo = date(2024, 1, 1)
        fine_periodo = date(2024, 2, 29)

        result = self.bilancio.calcola_totali_periodo(inizio_periodo, fine_periodo)
        expected_total_costi_fissi = 100.0 + 50.0
        expected_total_buste_paga = 1500.0 + 1200.0
        expected_total_costi = expected_total_costi_fissi + expected_total_buste_paga
        expected_total_ricavi = 30.0 + 70.0
        expected_risultato = expected_total_ricavi - expected_total_costi

        self.assertEqual(result["totale_costi_fissi"], expected_total_costi_fissi)
        self.assertEqual(result["totale_buste_paga"], expected_total_buste_paga)
        self.assertEqual(result["totale_costi"], expected_total_costi)
        self.assertEqual(result["totale_ricavi"], expected_total_ricavi)
        self.assertEqual(result["risultato"], expected_risultato)
        self.assertEqual(self.bilancio.totale_ricavi, expected_total_ricavi)

    def test_calcola_totali_periodo_vuoto(self):
        """Verifica il calcolo dei totali per un periodo senza dati."""
        # Nessun dato aggiunto, quindi tutte le liste sono vuote
        inizio_periodo = date(2024, 1, 1)
        fine_periodo = date(2024, 1, 31)

        result = self.bilancio.calcola_totali_periodo(inizio_periodo, fine_periodo)

        self.assertEqual(result["totale_costi_fissi"], 0.0)
        self.assertEqual(result["totale_buste_paga"], 0.0)
        self.assertEqual(result["totale_costi"], 0.0)
        self.assertEqual(result["totale_ricavi"], 0.0)
        self.assertEqual(result["risultato"], 0.0)
        self.assertEqual(self.bilancio.totale_ricavi, 0.0)

    def test_calcola_totali_periodo_limiti_inclusivi(self):
        """Verifica che i limiti di inizio e fine periodo siano inclusivi."""
        costo_inizio = MagicMock(spec=CostoFisso)
        costo_inizio.data = date(2024, 3, 1)
        costo_inizio.importo = 10.0

        costo_fine = MagicMock(spec=CostoFisso)
        costo_fine.data = date(2024, 3, 31)
        costo_fine.importo = 20.0

        busta_inizio = MagicMock(spec=BustaPaga)
        busta_inizio.mensilita = date(2024, 3, 1)
        busta_inizio.stipendio = 100.0

        ordine_fine = MagicMock(spec=Ordine)
        ordine_fine.data = date(2024, 3, 31)
        ordine_fine.importo = 50.0

        self.bilancio.aggiungi_costo_fisso(costo_inizio)
        self.bilancio.aggiungi_costo_fisso(costo_fine)
        self.bilancio.aggiungi_busta_paga(busta_inizio)
        self.bilancio.aggiungi_ordine(ordine_fine)

        inizio_periodo = date(2024, 3, 1)
        fine_periodo = date(2024, 3, 31)

        result = self.bilancio.calcola_totali_periodo(inizio_periodo, fine_periodo)

        self.assertEqual(result["totale_costi_fissi"], 30.0)
        self.assertEqual(result["totale_buste_paga"], 100.0)
        self.assertEqual(result["totale_ricavi"], 50.0)
        self.assertEqual(result["totale_costi"], 130.0)
        self.assertEqual(result["risultato"], -80.0)

    def test_calcola_totali_periodo_nessun_match(self):
        """Verifica il calcolo dei totali quando nessun dato rientra nel periodo."""
        self.bilancio.aggiungi_costo_fisso(self.mock_costo_fisso_out_of_period)
        self.bilancio.aggiungi_busta_paga(self.mock_busta_paga_out_of_period)
        self.bilancio.aggiungi_ordine(self.mock_ordine_out_of_period)

        inizio_periodo = date(2024, 1, 1)
        fine_periodo = date(2024, 1, 31)

        result = self.bilancio.calcola_totali_periodo(inizio_periodo, fine_periodo)

        self.assertEqual(result["totale_costi_fissi"], 0.0)
        self.assertEqual(result["totale_buste_paga"], 0.0)
        self.assertEqual(result["totale_costi"], 0.0)
        self.assertEqual(result["totale_ricavi"], 0.0)
        self.assertEqual(result["risultato"], 0.0)

    def test_str_representation(self):
        """Verifica la corretta rappresentazione stringa del Bilancio."""
        self.bilancio.aggiungi_costo_fisso(self.mock_costo_fisso_1)
        self.bilancio.aggiungi_busta_paga(self.mock_busta_paga_1)
        self.bilancio.aggiungi_ordine(self.mock_ordine_1)
        expected_str = ("Bilancio Globale:\n"
                        "Totale Costi: €1600.00\n"
                        "Totale Ricavi: €30.00")

        self.assertEqual(str(self.bilancio), expected_str)

    def test_str_representation_vuota(self):
        """Verifica la rappresentazione stringa quando il bilancio è vuoto."""
        expected_str = ("Bilancio Globale:\n"
                        "Totale Costi: €0.00\n"
                        "Totale Ricavi: €0.00")
        self.assertEqual(str(self.bilancio), expected_str)