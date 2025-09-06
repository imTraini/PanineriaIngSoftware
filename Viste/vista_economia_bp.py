import os
from PyQt6.QtWidgets import (
    QMainWindow, QTableWidget, QTableWidgetItem, QPushButton,
    QWidget, QMessageBox, QDialog, QVBoxLayout,
    QAbstractItemView, QHeaderView, QSizePolicy
)
from PyQt6 import uic
from PyQt6.QtGui import QColor, QPalette
from Controller.BustaPagaController import BustaPagaController
from Model.busta_paga import BustaPaga
from Viste.vista_scelta_economia import VistaSceltaEconomia


class VistaTutteBustePaga(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        ui_path = os.path.join(os.path.dirname(__file__), "vista_economia_bp.ui")
        uic.loadUi(ui_path, self)
        self.setWindowTitle("Visualizza Tutte le Buste Paga")
        self.controller = BustaPagaController()

        # Tabella a 4 colonne
        self.table = QTableWidget(self)
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Dipendente", "Mensilità", "Stipendio"])


        header = self.table.horizontalHeader()
        for col in range(self.table.columnCount() - 1):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(self.table.columnCount() - 1, QHeaderView.ResizeMode.ResizeToContents)


        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)



        p = self.table.palette()
        p.setColor(QPalette.ColorRole.Highlight, QColor(70, 70, 70))  # Colore di selezione
        p.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))  # Colore testo selezionato
        self.table.setPalette(p)


        self.btnBack = QPushButton("Indietro", self)
        self.btnBack.clicked.connect(self.onBack)


        central_widget = QWidget(self)
        layout = QVBoxLayout(central_widget)
        layout.addWidget(self.table)
        layout.addWidget(self.btnBack)
        self.setCentralWidget(central_widget)


        self.load_all_buste()

    def load_all_buste(self):
        lista = BustaPaga(None, None, None, None)._load()
        self.table.setRowCount(0)

        if not lista:
            QMessageBox.information(self, "Informazione", "Nessuna busta paga trovata.")
            return

        lista_ordinate = sorted(lista, key=lambda rec: rec["mensilità"])
        self.table.setRowCount(len(lista_ordinate))
        for row, bp in enumerate(lista_ordinate):
            id_item = QTableWidgetItem(str(bp["id"]))
            dip_item = QTableWidgetItem(
                bp["dipendente"]["nome"]
                if bp.get("dipendente", {}).get("nome")
                else "N/A"
            )
            mens_item = QTableWidgetItem(
                bp["mensilità"].isoformat()
                if hasattr(bp["mensilità"], "isoformat")
                else str(bp["mensilità"])
            )
            stipendio_item = QTableWidgetItem(f"€{bp['stipendio']:.2f}")

            self.table.setItem(row, 0, id_item)
            self.table.setItem(row, 1, dip_item)
            self.table.setItem(row, 2, mens_item)
            self.table.setItem(row, 3, stipendio_item)

    def onBack(self):
        self.close()
        # ricavo il vero main window (VistaHome)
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
