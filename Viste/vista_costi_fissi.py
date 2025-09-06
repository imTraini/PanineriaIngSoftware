import os
from datetime import date
from PyQt6.QtWidgets import (
    QMainWindow, QTableWidgetItem, QPushButton, QDialog, QMessageBox,
    QAbstractItemView, QHeaderView, QSizePolicy
)
from PyQt6.QtCore import QDate
from PyQt6 import uic
from Model.costo_fisso import CostoFisso
from Controller.CostoFissoController import CostoFissoController
from Viste.vista_scelta_economia import VistaSceltaEconomia
from PyQt6.QtWidgets import QWidget, QHBoxLayout
from PyQt6.QtCore import Qt



class VistaCostiFissi(QMainWindow):
    def __init__(self, parent=None):
        super(VistaCostiFissi, self).__init__(parent)
        ui_path = os.path.join(os.path.dirname(__file__), "vista_costi_fissi.ui")
        uic.loadUi(ui_path, self)
        self.tabellaCostiFissi.setHorizontalHeaderLabels([
            "ID", "Nome", "Importo", "Descrizione", "Data", "Azioni"
        ])

        # --- comportamento colonne ---
        header = self.tabellaCostiFissi.horizontalHeader()
        for col in range(5):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)

        self.tabellaCostiFissi.verticalHeader().setDefaultSectionSize(40)

        # collegamenti bottoni
        self.btnAggiungiCostoFisso.clicked.connect(self.apri_aggiungi_costo)
        self.btnBack.clicked.connect(self.onBack)

        # proprietà tabella
        self.tabellaCostiFissi.verticalHeader().setVisible(False)
        self.tabellaCostiFissi.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabellaCostiFissi.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        # carica dati
        self.load_costi_fissi()

    def load_costi_fissi(self):
        costi = CostoFisso()._load()
        self.tabellaCostiFissi.setRowCount(0)

        if not costi:
            QMessageBox.information(self, "Informazione", "Nessun costo fisso trovato.")
            return

        self.tabellaCostiFissi.setRowCount(len(costi))
        for row, costo in enumerate(costi):
            # colonne dati
            self.tabellaCostiFissi.setItem(row, 0, QTableWidgetItem(str(costo["id"])))
            self.tabellaCostiFissi.setItem(row, 1, QTableWidgetItem(costo["nome"]))
            self.tabellaCostiFissi.setItem(row, 2, QTableWidgetItem(f"€{costo['importo']:.2f}"))
            self.tabellaCostiFissi.setItem(row, 3, QTableWidgetItem(costo["descrizione"]))

            if hasattr(costo["data"], "year"):
                qdate = QDate(costo["data"].year, costo["data"].month, costo["data"].day)
            else:
                qdate = QDate.currentDate()
            self.tabellaCostiFissi.setItem(row, 4, QTableWidgetItem(qdate.toString("dd/MM/yyyy")))

            btnModifica = QPushButton("Modifica")
            btnModifica.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    border: 2px solid #165d8c;
                    border-radius: 10px;
                    padding: 4px 12px;
                    font-size: 14px;
                    color: #e0e0e0;
                    min-width: 100px;
                    min-height: 28px;
                }
                QPushButton:hover {
                    background-color: #1d72aa;
                    color: #ffffff;
                }
                QPushButton:pressed {
                    background-color: #12486b;
                }
            """)
            btnModifica.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
            btnModifica.clicked.connect(self.crea_lambda_modifica(costo["id"]))


            layout = QHBoxLayout()
            layout.setContentsMargins(10, 5, 10, 5)
            layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(btnModifica)

            container = QWidget()
            container.setLayout(layout)

            self.tabellaCostiFissi.setCellWidget(row, 5, container)

            self.tabellaCostiFissi.setRowHeight(row, 48)



    def crea_lambda_modifica(self, costo_id):
        return lambda checked: self.apri_modifica_costo(costo_id)

    def apri_aggiungi_costo(self):
        from .vista_aggiungi_costo_fisso import VistaAggiungiCostoFisso
        dialog = VistaAggiungiCostoFisso(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_costi_fissi()

    def apri_modifica_costo(self, costo_id):
        from .vista_modifica_costo_fisso import VistaModificaCostoFisso
        dialog = VistaModificaCostoFisso(costo_id, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_costi_fissi()

    def onBack(self):
        self.close()
        main_win = self.parent()
        dialog = VistaSceltaEconomia(main_win)
        result = dialog.exec()

        if result == 1:
            from Viste.vista_costi_fissi import VistaCostiFissi
            self.newView = VistaCostiFissi(main_win)
        elif result == 2:
            from Viste.vista_economia_bp import VistaTutteBustePaga
            self.newView = VistaTutteBustePaga(main_win)
        elif result == 3:
            from Viste.vista_economia_ordini import VistaOrdiniPagati
            self.newView = VistaOrdiniPagati(main_win)
        elif result == 4:
            from Viste.vista_bilancio import VistaBilancio
            self.newView = VistaBilancio(main_win)
        elif result == 5:
            from Viste.vista_statistiche import VistaStatisticheProdotti
            self.newView = VistaStatisticheProdotti(main_win)
        else:
            return

        self.newView.show()
