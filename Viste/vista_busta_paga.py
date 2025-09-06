from PyQt6.QtWidgets import (
    QMainWindow, QTableWidget, QTableWidgetItem, QPushButton, QVBoxLayout,
    QWidget, QMessageBox, QDialog, QFormLayout, QLineEdit, QDialogButtonBox, QDateEdit
)
from PyQt6.QtCore import Qt
import os
from datetime import date
from Controller.BustaPagaController import BustaPagaController


class BustaPagaDialog(QDialog):
    def __init__(self, parent=None, next_id=None):
        """
        Dialog per aggiungere una nuova busta paga.
        Il campo ID è precompilato con next_id e reso di sola lettura.
        L'utente inserisce la mensilità tramite QDateEdit e lo stipendio.
        """
        super().__init__(parent)
        self.setWindowTitle("Aggiungi Busta Paga")
        layout = QFormLayout(self)

        self.id_edit = QLineEdit(self)
        self.id_edit.setReadOnly(True)
        if next_id is not None:
            self.id_edit.setText(str(next_id))


        self.mensilita_edit = QDateEdit(self)
        self.mensilita_edit.setCalendarPopup(True)
        self.mensilita_edit.setDate(date.today())  # Imposta la data odierna

        self.stipendio_edit = QLineEdit(self)

        layout.addRow("ID:", self.id_edit)
        layout.addRow("Mensilità:", self.mensilita_edit)
        layout.addRow("Stipendio:", self.stipendio_edit)

        self.button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel,
            self
        )
        self.button_box.accepted.connect(self.on_accept)
        self.button_box.rejected.connect(self.reject)
        layout.addWidget(self.button_box)

    def on_accept(self):

        stipendio_str = self.stipendio_edit.text().strip()
        if not stipendio_str:
            QMessageBox.critical(self, "Errore di input", "Il campo Stipendio non può essere vuoto.")
            return
        try:
            stipendio = float(stipendio_str)
            if stipendio < 0:
                raise ValueError("Stipendio negativo")
        except ValueError:
            QMessageBox.critical(self, "Errore di input", "Il campo Stipendio deve essere un numero positivo.")
            return

        self.accept()

    def get_data(self):
        try:
            id_val = int(self.id_edit.text())
        except:
            id_val = None
        try:
            stipendio = float(self.stipendio_edit.text())
        except:
            stipendio = 0.0
        # Estrae la data da QDateEdit e la converte in datetime.date
        qdate = self.mensilita_edit.date()
        mensilita = date(qdate.year(), qdate.month(), qdate.day())
        return {
            "id": id_val,
            "mensilita": mensilita,
            "stipendio": stipendio,
        }

class VistaBustePaga(QMainWindow):
    def __init__(self, dipendente, parent=None):
        super().__init__(parent)
        self.dipendente = dipendente
        nome = self.dipendente.nome       # o .get("nome") se è dict
        id_dip  = self.dipendente.id_dipendente  # o .get("id")
        self.setWindowTitle(
            f"Gestione Busta Paga – {nome} (ID {id_dip})")
        self.controller = BustaPagaController()

        # Creazione della tabella per visualizzare le buste paga
        self.table = QTableWidget(self)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Mensilità", "Stipendio"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)


        from PyQt6.QtWidgets import QAbstractItemView
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)


        self.btnAggiungi = QPushButton("Aggiungi Busta Paga", self)
        self.btnAggiungi.clicked.connect(self.onAggiungiBusta)
        self.btnElimina = QPushButton("Elimina Busta Paga", self)
        self.btnElimina.clicked.connect(self.onEliminaBusta)


        central_widget = QWidget(self)
        layout = QVBoxLayout(central_widget)
        layout.addWidget(self.table)
        layout.addWidget(self.btnAggiungi)
        layout.addWidget(self.btnElimina)
        self.setCentralWidget(central_widget)


        self.load_buste()


    def load_buste(self):
        """
        Carica la lista delle buste paga associate al dipendente, la ordina per data (mensilità)
        e popola la tabella.
        """
        lista = self.controller.get_buste_per_dipendente(self.dipendente)
        lista_ordinate = sorted(lista, key=lambda record: record["mensilità"],reverse=True)
        self.table.setRowCount(0)
        if lista_ordinate:
            self.table.setRowCount(len(lista_ordinate))
            for row, bp in enumerate(lista_ordinate):
                id_item = QTableWidgetItem(str(bp["id"]))
                mensilita_item = QTableWidgetItem(
                    bp["mensilità"].isoformat() if hasattr(bp["mensilità"], "isoformat") else str(bp["mensilità"])
                )
                stipendio_item = QTableWidgetItem(str(bp["stipendio"]))
                self.table.setItem(row, 0, id_item)
                self.table.setItem(row, 1, mensilita_item)
                self.table.setItem(row, 2, stipendio_item)
        else:
            print("Nessuna busta paga trovata per questo dipendente.")

    def onAggiungiBusta(self):
        next_id = self.controller.get_next_busta_id()  # Usa il metodo globale per il prossimo ID
        dialog = BustaPagaDialog(self, next_id=next_id)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            self.controller.aggiungi_busta_paga(data["id"], self.dipendente, data["mensilita"], data["stipendio"])
            QMessageBox.information(self, "Aggiungi Busta Paga", "Busta paga aggiunta.")
            self.load_buste()

    def onEliminaBusta(self):
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Elimina Busta Paga", "Seleziona una busta paga dalla tabella.")
            return
        bp_id_item = self.table.item(current_row, 0)
        if bp_id_item:
            bp_id = int(bp_id_item.text())
            reply = QMessageBox.question(
                self,
                "Conferma Eliminazione",
                "Sei sicuro di voler eliminare questa busta paga?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.Yes:
                if self.controller.rimuovi_busta_paga(bp_id):
                    QMessageBox.information(self, "Elimina Busta Paga", "Busta paga eliminata.")
                    self.load_buste()
                else:
                    QMessageBox.warning(self, "Elimina Busta Paga", "Impossibile eliminare la busta paga.")
