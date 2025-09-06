import os
from PyQt6.QtWidgets import (
    QMainWindow, QTableWidget, QTableWidgetItem, QPushButton,
    QVBoxLayout, QWidget, QMessageBox, QAbstractItemView, QHeaderView
)
from PyQt6 import uic
from Controller.OrdineController import OrdineController
from Model.ordine import Ordine
from Viste.vista_scelta_economia import VistaSceltaEconomia

class VistaOrdiniPagati(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        ui_path = os.path.join(os.path.dirname(__file__), "vista_economia_ordini.ui")
        uic.loadUi(ui_path, self)
        self.setWindowTitle("Riepilogo Ordini Pagati")
        self.controller = OrdineController()


        self.table = QTableWidget(self)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Data", "Importo"])


        header = self.table.horizontalHeader()

        for col in range(2):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)

        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)


        self.table.verticalHeader().setDefaultSectionSize(40)
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)


        self.btnBack = QPushButton("Indietro", self)
        self.btnBack.clicked.connect(self.onBack)


        central_widget = QWidget(self)
        layout = QVBoxLayout(central_widget)
        layout.addWidget(self.table)
        layout.addWidget(self.btnBack)
        self.setCentralWidget(central_widget)


        self.load_ordini_pagati()

    def load_ordini_pagati(self):
        ordine_model = Ordine()
        lista = ordine_model.leggi_tutti_ordini()
        lista_pagati = [o for o in lista if o.get("pagamento") is True]

        if not lista_pagati:
            QMessageBox.information(self, "Informazione", "Nessun ordine pagato trovato.")
            self.table.setRowCount(0)
            return

        lista_pagati.sort(key=lambda rec: rec["data"])
        self.table.setRowCount(len(lista_pagati))
        for row, ordine in enumerate(lista_pagati):
            id_item = QTableWidgetItem(str(ordine["id"]))
            data = ordine["data"]
            data_item = QTableWidgetItem(
                data.isoformat() if hasattr(data, "isoformat") else str(data)
            )
            importo_item = QTableWidgetItem(f"€{ordine['importo']:.2f}")

            self.table.setItem(row, 0, id_item)
            self.table.setItem(row, 1, data_item)
            self.table.setItem(row, 2, importo_item)

    def onBack(self):
        self.close()
        # ricavo il vero main window (VistaHome)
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
