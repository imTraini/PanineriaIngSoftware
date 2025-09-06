import os
from datetime import date
from PyQt6.QtWidgets import QDialog, QMessageBox, QDialogButtonBox, QPushButton
from PyQt6.QtCore import QDate
from PyQt6 import uic
from Controller.CostoFissoController import CostoFissoController
from Model.costo_fisso import CostoFisso

class VistaModificaCostoFisso(QDialog):
    def __init__(self, costo_id, parent=None):
        super(VistaModificaCostoFisso, self).__init__(parent)

        ui_path = os.path.join(os.path.dirname(__file__), "vista_modifica_costo_fisso.ui")
        uic.loadUi(ui_path, self)
        parent_ss = parent.styleSheet() if parent else ""
        dialog_ss = self.styleSheet()     # caricato da .ui
        self.setStyleSheet(parent_ss + "\n" + dialog_ss)
        self.setWindowTitle("Modifica Costo Fisso")
        self.costo_id = costo_id
        self.controller = CostoFissoController()

        # Carica il record da modificare
        model = CostoFisso()
        costo_data = None
        lista = model._load()
        for rec in lista:
            if rec["id"] == costo_id:
                costo_data = rec
                break

        if costo_data is None:
            QMessageBox.critical(self, "Errore", "Costo fisso non trovato.")
            self.reject()
            return

        # Imposta i campi con i dati attuali
        self.nomeInput.setText(costo_data["nome"])
        self.importoInput.setText(str(costo_data["importo"]))
        self.descrizioneInput.setText(costo_data["descrizione"])

        self.dataInput.setDate(QDate(costo_data["data"].year, costo_data["data"].month, costo_data["data"].day))


        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)

        self.btnElimina = QPushButton("Elimina")
        self.buttonBox.addButton(self.btnElimina, QDialogButtonBox.ButtonRole.DestructiveRole)

        self.buttonBox.accepted.connect(self.custom_accept)
        self.buttonBox.rejected.connect(self.reject)
        self.btnElimina.clicked.connect(self.elimina_costo)

    def custom_accept(self):
        try:
            new_importo = float(self.importoInput.text())
        except ValueError:
            QMessageBox.critical(self, "Errore di input", "L'importo deve essere numerico.")
            return

        qdate = self.dataInput.date()
        py_date = date(qdate.year(), qdate.month(), qdate.day())

        self.controller.aggiorna_costo_fisso(
            id_costo=self.costo_id,
            nome=self.nomeInput.text(),
            importo=new_importo,
            descrizione=self.descrizioneInput.text(),
            data=py_date
        )
        self.accept()

    def elimina_costo(self):
        reply = QMessageBox.question(
            self,
            "Conferma Eliminazione",
            "Sei sicuro di voler eliminare questo costo fisso?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.controller.rimuovi_costo_fisso(self.costo_id)
            self.accept()
