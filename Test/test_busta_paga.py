import unittest
from unittest.mock import patch, MagicMock
import os
from datetime import date

from Model.busta_paga import BustaPaga, FILE_PATH
from Model.dipendente import Dipendente

class TestBustaPaga(unittest.TestCase):

    def setUp(self):
        self.mock_dipendente = MagicMock(spec=Dipendente)
        self.mock_dipendente.id_dipendente = 101
        self.mock_dipendente.nome = "Mario Rossi"

    def test_creazione_busta_paga(self):
        """Verifica che una BustaPaga sia creata correttamente."""
        mensilita = date(2024, 6, 1)
        stipendio = 1500.75

        busta = BustaPaga(
            id_busta=1,
            dipendente=self.mock_dipendente,
            mensilita=mensilita,
            stipendio=stipendio
        )

        self.assertEqual(busta.id_busta, 1)
        self.assertEqual(busta.dipendente, self.mock_dipendente)
        self.assertEqual(busta.mensilita, mensilita)
        self.assertEqual(busta.stipendio, stipendio)
        self.assertIsInstance(busta.dipendente, MagicMock)

    def test_str_representation(self):
        """Verifica la corretta rappresentazione stringa della BustaPaga."""
        mensilita = date(2024, 7, 1) # Mese di Luglio
        stipendio = 2000.00

        busta = BustaPaga(
            id_busta=2,
            dipendente=self.mock_dipendente,
            mensilita=mensilita,
            stipendio=stipendio
        )

        expected_str = (f"[ID: {busta.id_busta}] Busta Paga di {busta.dipendente.nome} - "
                        f"Mensilità: {busta.mensilita.strftime('%B %Y')} - "
                        f"Stipendio: €{busta.stipendio:.2f}")

        self.assertEqual(str(busta), expected_str)

    def test_get_info_busta_paga(self):
        """Verifica che get_info_busta_paga restituisca il dizionario corretto."""
        mensilita = date(2024, 8, 1)
        stipendio = 1800.50

        busta = BustaPaga(
            id_busta=3,
            dipendente=self.mock_dipendente,
            mensilita=mensilita,
            stipendio=stipendio
        )

        info = busta.get_info_busta_paga()

        self.assertIsInstance(info, dict)
        self.assertEqual(info["id"], 3)
        self.assertEqual(info["dipendente"]["id"], self.mock_dipendente.id_dipendente)
        self.assertEqual(info["dipendente"]["nome"], self.mock_dipendente.nome)
        self.assertEqual(info["mensilità"], mensilita)
        self.assertEqual(info["stipendio"], stipendio)

    @patch('Model.busta_paga.os.path.isfile', return_value=True)
    @patch('Model.busta_paga.open', new_callable=MagicMock)
    @patch('Model.busta_paga.os.makedirs')
    @patch('Model.busta_paga.pickle')
    def test_load_success(self, mock_pickle, mock_makedirs, mock_open, mock_isfile):
        """Verifica che _load carichi i dati correttamente da un file esistente."""
        mock_pickle.load.return_value = [{"id": 1, "stipendio": 1000.0}]

        bp_instance = BustaPaga(1, self.mock_dipendente, date.today(), 0.0)
        data = bp_instance._load()

        self.assertEqual(data, [{"id": 1, "stipendio": 1000.0}])
        mock_isfile.assert_called_once()
        mock_open.assert_called_once_with(FILE_PATH, 'rb')
        mock_pickle.load.assert_called_once()

    @patch('Model.busta_paga.os.path.isfile', return_value=False)
    @patch('Model.busta_paga.open', new_callable=MagicMock)
    @patch('Model.busta_paga.os.makedirs')
    @patch('Model.busta_paga.pickle')
    def test_load_file_not_found(self, mock_pickle, mock_makedirs, mock_open, mock_isfile):
        """Verifica che _load ritorni lista vuota se il file non esiste."""
        bp_instance = BustaPaga(1, self.mock_dipendente, date.today(), 0.0)
        data = bp_instance._load()

        self.assertEqual(data, [])
        mock_isfile.assert_called_once()
        mock_open.assert_not_called()
        mock_pickle.load.assert_not_called()

    @patch('Model.busta_paga.os.path.isfile', return_value=True)
    @patch('Model.busta_paga.open', new_callable=MagicMock)
    @patch('Model.busta_paga.os.makedirs')
    @patch('Model.busta_paga.pickle')
    def test_load_eof_error(self, mock_pickle, mock_makedirs, mock_open, mock_isfile):
        """Verifica che _load gestisca EOFError (file vuoto o corrotto) correttamente."""
        mock_pickle.load.side_effect = EOFError

        bp_instance = BustaPaga(1, self.mock_dipendente, date.today(), 0.0)
        data = bp_instance._load()

        self.assertEqual(data, [])
        mock_open.assert_called_once()
        mock_pickle.load.assert_called_once()


    @patch('Model.busta_paga.os.path.exists', return_value=True)
    @patch('Model.busta_paga.open', new_callable=MagicMock)
    @patch('Model.busta_paga.os.makedirs')
    @patch('Model.busta_paga.pickle')
    def test_save(self, mock_pickle, mock_makedirs, mock_open, mock_exists):
        """Verifica che _save salvi i dati correttamente."""
        test_list = [{"id": 1, "stipendio": 1000.0}]
        mock_file_handle = MagicMock()
        mock_open.return_value.__enter__.return_value = mock_file_handle

        bp_instance = BustaPaga(1, self.mock_dipendente, date.today(), 0.0)
        bp_instance._save(test_list)

        mock_makedirs.assert_not_called()
        mock_open.assert_called_once_with(FILE_PATH, 'wb')

        mock_pickle.dump.assert_called_once_with(test_list, mock_file_handle)

    @patch('Model.busta_paga.os.path.exists', return_value=False)
    @patch('Model.busta_paga.open', new_callable=MagicMock)
    @patch('Model.busta_paga.os.makedirs')
    @patch('Model.busta_paga.pickle')
    def test_save_creates_directory(self, mock_pickle, mock_makedirs, mock_open, mock_exists):
        """Verifica che _save crei la directory se non esiste."""
        test_list = [{"id": 1, "stipendio": 1000.0}]
        mock_file_handle = MagicMock()
        mock_open.return_value.__enter__.return_value = mock_file_handle

        bp_instance = BustaPaga(1, self.mock_dipendente, date.today(), 0.0)
        bp_instance._save(test_list)

        mock_makedirs.assert_called_once_with(os.path.dirname(FILE_PATH))
        mock_open.assert_called_once_with(FILE_PATH, 'wb')

        mock_pickle.dump.assert_called_once_with(test_list, mock_file_handle)

    @patch('Model.busta_paga.BustaPaga._load')
    @patch('Model.busta_paga.BustaPaga._save')
    def test_aggiungi_busta_paga(self, mock_save, mock_load):
        """Verifica che aggiungi_busta_paga chiami load, aggiunga dati e salvi."""
        mock_load.return_value = [] # Inizialmente il "file" è vuoto

        mensilita = date(2024, 9, 1)
        stipendio = 2200.00

        busta = BustaPaga(None, None, None, None)
        busta.aggiungi_busta_paga(
            id_busta=4,
            dipendente=self.mock_dipendente,
            mensilita=mensilita,
            stipendio=stipendio
        )

        mock_load.assert_called_once()
        mock_save.assert_called_once()
        saved_data = mock_save.call_args[0][0]
        self.assertEqual(len(saved_data), 1)
        self.assertEqual(saved_data[0]["id"], 4)
        self.assertEqual(saved_data[0]["dipendente"]["id"], self.mock_dipendente.id_dipendente)
        self.assertEqual(saved_data[0]["stipendio"], stipendio)
        self.assertEqual(saved_data[0]["mensilità"], mensilita)
        self.assertEqual(busta.id_busta, 4)
        self.assertEqual(busta.stipendio, stipendio)

    @patch('Model.busta_paga.BustaPaga._load')
    def test_get_buste_per_dipendente(self, mock_load):
        """Verifica che get_buste_per_dipendente ritorni le buste corrette."""
        mock_dipendente_2 = MagicMock(spec=Dipendente)
        mock_dipendente_2.id_dipendente = 202
        mock_dipendente_2.nome = "Giulia Verdi"
        mock_load.return_value = [
            {"id": 1, "dipendente": {"id": 101, "nome": "Mario Rossi"}, "mensilità": date(2024, 1, 1), "stipendio": 1500.0},
            {"id": 2, "dipendente": {"id": 202, "nome": "Giulia Verdi"}, "mensilità": date(2024, 1, 1), "stipendio": 1600.0},
            {"id": 3, "dipendente": {"id": 101, "nome": "Mario Rossi"}, "mensilità": date(2024, 2, 1), "stipendio": 1550.0},
            {"id": 4, "dipendente": {"id": 303, "nome": "Luca Bianchi"}, "mensilità": date(2024, 1, 1), "stipendio": 1700.0}
        ]
        buste_mario = BustaPaga.get_buste_per_dipendente(self.mock_dipendente)
        self.assertEqual(len(buste_mario), 2)
        self.assertEqual(buste_mario[0]["id"], 1)
        self.assertEqual(buste_mario[1]["id"], 3)
        self.assertEqual(buste_mario[0]["dipendente"]["id"], self.mock_dipendente.id_dipendente)
        buste_giulia = BustaPaga.get_buste_per_dipendente(mock_dipendente_2)
        self.assertEqual(len(buste_giulia), 1)
        self.assertEqual(buste_giulia[0]["id"], 2)
        self.assertEqual(buste_giulia[0]["dipendente"]["id"], mock_dipendente_2.id_dipendente)
        mock_dipendente_no_buste = MagicMock(spec=Dipendente)
        mock_dipendente_no_buste.id_dipendente = 999
        buste_nessuno = BustaPaga.get_buste_per_dipendente(mock_dipendente_no_buste)
        self.assertEqual(len(buste_nessuno), 0)

        mock_load.assert_called()