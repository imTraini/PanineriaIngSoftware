import os
from datetime import date
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QDateEdit, QPushButton, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6 import uic

from Controller.BilancioController import BilancioController
from Viste.vista_scelta_economia import VistaSceltaEconomia


class VistaBilancio(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        ui_path = os.path.join(os.path.dirname(__file__), "vista_bilancio.ui")
        uic.loadUi(ui_path, self)
        self.setWindowTitle("Vista Bilancio")
        self.controller = BilancioController()

        # Widget centrale e layout principale
        central_widget = QWidget(self)
        main_layout = QVBoxLayout(central_widget)

        # Sezione Bilancio Globale
        global_layout = QVBoxLayout()
        self.btnGlobal = QPushButton("Visualizza Bilancio Globale", self)
        self.btnGlobal.clicked.connect(self.visualizza_bilancio_globale)
        self.lblGlobal = QLabel("", self)
        self.lblGlobal.setAlignment(Qt.AlignmentFlag.AlignCenter)
        global_layout.addWidget(self.btnGlobal)
        global_layout.addWidget(self.lblGlobal)

        # Sezione Bilancio per Intervallo
        intervallo_layout = QHBoxLayout()
        self.start_date_edit = QDateEdit(self)
        self.start_date_edit.setCalendarPopup(True)
        self.start_date_edit.setDate(self.current_qdate())
        self.end_date_edit = QDateEdit(self)
        self.end_date_edit.setCalendarPopup(True)
        self.end_date_edit.setDate(self.current_qdate())
        intervallo_layout.addWidget(QLabel("Data Inizio:", self))
        intervallo_layout.addWidget(self.start_date_edit)
        intervallo_layout.addWidget(QLabel("Data Fine:", self))
        intervallo_layout.addWidget(self.end_date_edit)

        self.btnCalcolaIntervallo = QPushButton("Calcola Bilancio per Intervallo", self)
        self.btnCalcolaIntervallo.clicked.connect(self.calcola_bilancio_intervallo)
        self.lblIntervallo = QLabel("", self)
        self.lblIntervallo.setAlignment(Qt.AlignmentFlag.AlignCenter)


        self.btnBack = QPushButton("Indietro", self)
        self.btnBack.clicked.connect(self.onBack)


        main_layout.addLayout(global_layout)
        main_layout.addLayout(intervallo_layout)
        main_layout.addWidget(self.btnCalcolaIntervallo)
        main_layout.addWidget(self.lblIntervallo)
        main_layout.addWidget(self.btnBack)

        self.setCentralWidget(central_widget)

    def current_qdate(self):
        """Restituisce un QDate corrispondente alla data odierna."""
        today = date.today()
        from PyQt6.QtCore import QDate
        return QDate(today.year, today.month, today.day)

    def visualizza_bilancio_globale(self):
        totali = self.controller.calcola_totali_periodo(
            date(1, 1, 1), date(9999, 12, 31)
        )
        result_str = (
            f"Bilancio Globale:\n"
            f"Totale Costi Fissi: €{totali['totale_costi_fissi']:.2f}\n"
            f"Totale Buste Paga: €{totali['totale_buste_paga']:.2f}\n"
            f"Totale Costi: €{totali['totale_costi']:.2f}\n"
            f"Totale Ricavi (Ordini): €{totali['totale_ricavi']:.2f}\n"
            f"Risultato (Ricavi - Costi): €{totali['risultato']:.2f}"
        )
        self.lblGlobal.setText(result_str)

    def calcola_bilancio_intervallo(self):
        start_qdate = self.start_date_edit.date()
        end_qdate = self.end_date_edit.date()
        start_py = date(start_qdate.year(), start_qdate.month(), start_qdate.day())
        end_py   = date(end_qdate.year(),   end_qdate.month(),   end_qdate.day())

        if start_py > end_py:
            QMessageBox.warning(
                self, "Errore",
                "La data di inizio deve essere precedente a quella di fine."
            )
            return

        totali = self.controller.calcola_totali_periodo(start_py, end_py)
        result_str = (
            f"Bilancio per il periodo {start_py} - {end_py}:\n"
            f"Totale Costi Fissi: €{totali['totale_costi_fissi']:.2f}\n"
            f"Totale Buste Paga: €{totali['totale_buste_paga']:.2f}\n"
            f"Totale Costi: €{totali['totale_costi']:.2f}\n"
            f"Totale Ricavi (Ordini): €{totali['totale_ricavi']:.2f}\n"
            f"Risultato (Ricavi - Costi): €{totali['risultato']:.2f}"
        )
        self.lblIntervallo.setText(result_str)

    def onBack(self):
        self.close()

        main_win = self.parent()
        dialog = VistaSceltaEconomia(main_win)
        result = dialog.exec()

        if result == 1:
            from Viste.vista_costi_fissi     import VistaCostiFissi
            self.newView = VistaCostiFissi(main_win)
        elif result == 2:
            from Viste.vista_economia_bp     import VistaTutteBustePaga
            self.newView = VistaTutteBustePaga(main_win)
        elif result == 3:
            from Viste.vista_economia_ordini import VistaOrdiniPagati
            self.newView = VistaOrdiniPagati(main_win)
        elif result == 4:
            from Viste.vista_bilancio        import VistaBilancio
            self.newView = VistaBilancio(main_win)
        elif result == 5:
            from Viste.vista_statistiche import VistaStatisticheProdotti
            self.newView = VistaStatisticheProdotti(main_win)
        else:
            return

        self.newView.show()
