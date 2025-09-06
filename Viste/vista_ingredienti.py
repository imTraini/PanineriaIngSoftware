import os
from functools import partial

from PyQt6.QtWidgets import QAbstractItemView, QHeaderView
from PyQt6.QtCore import Qt


from PyQt6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QPushButton,
    QDialog,
    QFormLayout,
    QLineEdit,
    QDialogButtonBox,
    QMessageBox,
    QHeaderView
)
from PyQt6 import uic

from Model.ingrediente import Ingrediente
from Controller.IngredienteController import IngredienteController


class VistaIngredienti(QMainWindow):
    def __init__(self, parent=None):
        super(VistaIngredienti, self).__init__(parent)

        ui_path = os.path.join(os.path.dirname(__file__), "vista_ingredienti.ui")
        uic.loadUi(ui_path, self)


        self.searchInput = self.findChild(QLineEdit, "searchInput")
        self.btnCerca = self.findChild(QPushButton, "btnCerca")
        if self.searchInput and self.btnCerca:
            self.btnCerca.clicked.connect(self.cerca_ingredienti)


        self.btnAggiungiIngrediente.clicked.connect(self.apri_aggiungi_ingrediente)

        # ——— Configura tabellaIngredienti ———
        # 1) Non-editable
        self.tabellaIngredienti.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )
        # 2) Selezione riga intera
        self.tabellaIngredienti.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        # 3) Nascondi indice verticale
        self.tabellaIngredienti.verticalHeader().setVisible(False)
        # 4) Troncamento testi lunghi
        self.tabellaIngredienti.setWordWrap(False)
        self.tabellaIngredienti.setTextElideMode(Qt.TextElideMode.ElideRight)

        # 5) Auto-resize solo colonna "Nome" (indice 1)
        header = self.tabellaIngredienti.horizontalHeader()
        header.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.ResizeToContents
        )
        # resto colonne manual resize
        for col in range(self.tabellaIngredienti.columnCount()):
            if col != 1:
                header.setSectionResizeMode(
                    col,
                    QHeaderView.ResizeMode.Stretch
                )

        # 6) Altezza righe adattiva all’avvio
        self.tabellaIngredienti.verticalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        # Carica e visualizza la lista degli ingredienti all'avvio
        self.load_ingredienti()

        # Appena fatta la tabella, mostra l’avviso se serve
        self.mostra_avviso_scorte()


    def load_ingredienti(self):
        controller = IngredienteController()
        ingrediente_model = Ingrediente()
        ingredienti = ingrediente_model.leggi_tutti_gli_ingredienti()

        self.tabellaIngredienti.setRowCount(0)

        if ingredienti:
            self.tabellaIngredienti.setRowCount(len(ingredienti))
            for row, ing in enumerate(ingredienti):
                id_item = QTableWidgetItem(str(ing.get("id", "")))
                nome_item = QTableWidgetItem(str(ing.get("nome", "")))
                descrizione_item = QTableWidgetItem(str(ing.get("descrizione", "")))
                allergeni_item = QTableWidgetItem(str(ing.get("allergeni", "")))
                quantita_item = QTableWidgetItem(str(ing.get("quantita", "")))

                self.tabellaIngredienti.setItem(row, 0, id_item)
                self.tabellaIngredienti.setItem(row, 1, nome_item)
                self.tabellaIngredienti.setItem(row, 2, descrizione_item)
                self.tabellaIngredienti.setItem(row, 3, allergeni_item)
                self.tabellaIngredienti.setItem(row, 4, quantita_item)

                btnModifica = QPushButton("Modifica")
                btnModifica.clicked.connect(partial(self.apri_modifica_ingrediente, ing.get("id")))
                self.tabellaIngredienti.setCellWidget(row, 5, btnModifica)

        self.tabellaIngredienti.resizeRowsToContents()



    def mostra_avviso_scorte(self):
        modello = Ingrediente()
        tutti = modello.leggi_tutti_gli_ingredienti()

        low = [f"{ing['nome']} ({ing['quantita']})" for ing in tutti if 0 < ing['quantita'] <= 5]

        empty = [f"{ing['nome']}" for ing in tutti if ing['quantita'] == 0]

        sections = []
        if low:
            sections.append("In esaurimento:\n" + "\n".join(low))
        if empty:
            sections.append("Terminati:\n" + "\n".join(empty))
        if not sections:
            return

        msg = "\n\n---\n\n".join(sections)
        QMessageBox.warning(self, "Attenzione scorte", msg)


    def cerca_ingredienti(self):
        try:
            query = self.searchInput.text().strip()
            if query == "":
                self.load_ingredienti()
                return

            controller = IngredienteController()
            risultati = controller.ricerca_ingrediente_nome(query)
            self.tabellaIngredienti.setRowCount(0)

            if risultati:
                self.tabellaIngredienti.setRowCount(len(risultati))
                for row, ing in enumerate(risultati):
                    id_item = QTableWidgetItem(str(ing.get("id", "")))
                    nome_item = QTableWidgetItem(str(ing.get("nome", "")))
                    descrizione_item = QTableWidgetItem(str(ing.get("descrizione", "")))
                    allergeni_item = QTableWidgetItem(str(ing.get("allergeni", "")))
                    quantita_item = QTableWidgetItem(str(ing.get("quantita", "")))

                    self.tabellaIngredienti.setItem(row, 0, id_item)
                    self.tabellaIngredienti.setItem(row, 1, nome_item)
                    self.tabellaIngredienti.setItem(row, 2, descrizione_item)
                    self.tabellaIngredienti.setItem(row, 3, allergeni_item)
                    self.tabellaIngredienti.setItem(row, 4, quantita_item)

                    btnModifica = QPushButton("Modifica")
                    btnModifica.clicked.connect(partial(self.apri_modifica_ingrediente, ing.get("id")))
                    self.tabellaIngredienti.setCellWidget(row, 5, btnModifica)

        except Exception as e:
            QMessageBox.critical(self, "Errore", f"Errore durante la ricerca: {e}")


    def apri_aggiungi_ingrediente(self):
        dialog = VistaAggiungiIngrediente(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_ingredienti()
            self.mostra_avviso_scorte()

    def apri_modifica_ingrediente(self, ingredient_id):
        dialog = VistaModificaIngrediente(ingredient_id, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_ingredienti()
            self.mostra_avviso_scorte()




class VistaAggiungiIngrediente(QDialog):
    def __init__(self, parent=None):
        super(VistaAggiungiIngrediente, self).__init__(parent)
        self.setWindowTitle("Aggiungi Ingrediente")
        layout = QFormLayout(self)

        self.nomeInput = QLineEdit(self)
        self.descrizioneInput = QLineEdit(self)
        self.allergeniInput = QLineEdit(self)
        self.quantitaInput = QLineEdit(self)

        layout.addRow("Nome:", self.nomeInput)
        layout.addRow("Descrizione:", self.descrizioneInput)
        layout.addRow("Allergeni:", self.allergeniInput)
        layout.addRow("Quantità:", self.quantitaInput)

        self.buttonBox = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel,
            self
        )
        self.buttonBox.button(QDialogButtonBox.StandardButton.Cancel).setText("Annulla")
        self.buttonBox.accepted.connect(self.on_accept)
        self.buttonBox.rejected.connect(self.reject)
        layout.addRow(self.buttonBox)

    def on_accept(self):
        controller = IngredienteController()
        try:
            new_quantita = int(self.quantitaInput.text())
        except ValueError:
            QMessageBox.critical(self, "Errore di input", "La quantità deve essere numerica.")
            return

        if not self.nomeInput.text().strip():
            QMessageBox.critical(self, "Errore di input", "Il campo Nome non può essere vuoto.")
            return

        success = controller.aggiungi_ingrediente(
            nome=self.nomeInput.text(),
            descrizione=self.descrizioneInput.text(),
            allergeni=self.allergeniInput.text(),
            quantita=new_quantita
        )

        if success:
            self.accept()
        else:
            QMessageBox.warning(self, "Ingrediente già esistente", f"L'ingrediente '{self.nomeInput.text()}' esiste già.")


class VistaModificaIngrediente(QDialog):
    def __init__(self, ingredient_id, parent=None):
        super(VistaModificaIngrediente, self).__init__(parent)
        self.setWindowTitle("Modifica Ingrediente")
        try:
            self.ingredient_id = int(ingredient_id)
        except ValueError:
            QMessageBox.critical(self, "Errore", "ID ingrediente non valido.")
            self.reject()
            return

        self.controller = IngredienteController()
        modello = Ingrediente()
        ing = modello.ricerca_ingrediente_id(self.ingredient_id)
        if ing is None:
            QMessageBox.critical(self, "Errore", "Ingrediente non trovato.")
            self.reject()
            return

        layout = QFormLayout(self)
        self.nomeInput = QLineEdit(self)
        self.nomeInput.setText(ing.nome or "")
        self.descrizioneInput = QLineEdit(self)
        self.descrizioneInput.setText(ing.descrizione or "")
        self.allergeniInput = QLineEdit(self)
        self.allergeniInput.setText(ing.allergeni or "")
        self.quantitaInput = QLineEdit(self)
        self.quantitaInput.setText(str(ing.quantita) if ing.quantita is not None else "")

        layout.addRow("Nome:", self.nomeInput)
        layout.addRow("Descrizione:", self.descrizioneInput)
        layout.addRow("Allergeni:", self.allergeniInput)
        layout.addRow("Quantità:", self.quantitaInput)

        self.buttonBox = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel,
            self
        )
        self.buttonBox.button(QDialogButtonBox.StandardButton.Cancel).setText("Annulla")
        btnElimina = QPushButton("Elimina")
        self.buttonBox.addButton(btnElimina, QDialogButtonBox.ButtonRole.DestructiveRole)
        self.buttonBox.accepted.connect(self.on_accept)
        self.buttonBox.rejected.connect(self.reject)
        btnElimina.clicked.connect(self.elimina_ingrediente)
        layout.addRow(self.buttonBox)

    def on_accept(self):
        try:
            new_quantita = int(self.quantitaInput.text())
        except ValueError:
            QMessageBox.critical(self, "Errore di input", "La quantità deve essere numerica.")
            return

        self.controller.aggiorna_ingrediente(
            id=self.ingredient_id,
            nome=self.nomeInput.text(),
            descrizione=self.descrizioneInput.text(),
            allergeni=self.allergeniInput.text(),
            quantita=new_quantita
        )
        super().accept()

    def elimina_ingrediente(self):
        reply = QMessageBox.question(
            self,
            "Conferma Eliminazione",
            "Sei sicuro di voler eliminare questo ingrediente?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.controller.rimuovi_ingrediente(self.ingredient_id)
            super().accept()
