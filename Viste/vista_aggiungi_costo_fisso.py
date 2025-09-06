import os
from datetime import date
from PyQt6.QtWidgets import QDialog, QMessageBox, QDialogButtonBox
from PyQt6.QtCore import QDate
from PyQt6 import uic
from Controller.CostoFissoController import CostoFissoController

class VistaAggiungiCostoFisso(QDialog):
    def __init__(self, parent=None):
        super(VistaAggiungiCostoFisso, self).__init__(parent)
        ui_path = os.path.join(os.path.dirname(__file__), "vista_aggiungi_costo_fisso.ui")
        uic.loadUi(ui_path, self)
        parent_ss = parent.styleSheet() if parent else ""
        dialog_ss = self.styleSheet()     # caricato da .ui
        self.setStyleSheet(parent_ss + "\n" + dialog_ss)
        self.setWindowTitle("Aggiungi Costo Fisso")


        self.buttonBox.setStandardButtons(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )

        self.buttonBox.button(QDialogButtonBox.StandardButton.Ok).setText("Inserisci")

        self.dataInput.setCalendarPopup(True)
        self.dataInput.setDate(QDate.currentDate())
        self.buttonBox.accepted.connect(self.custom_accept)
        self.buttonBox.rejected.connect(self.reject)

    def custom_accept(self):
        controller = CostoFissoController()
        try:
            new_importo = float(self.importoInput.text())
        except ValueError:
            QMessageBox.critical(self, "Errore di input", "L'importo deve essere numerico.")
            return

        if not self.nomeInput.text().strip():
            QMessageBox.critical(self, "Errore di input", "Il campo Nome non può essere vuoto.")
            return

        qdate = self.dataInput.date()
        py_date = date(qdate.year(), qdate.month(), qdate.day())

        controller.aggiungi_costo_fisso(
            nome=self.nomeInput.text(),
            importo=new_importo,
            descrizione=self.descrizioneInput.text(),
            data=py_date
        )
        self.accept()
