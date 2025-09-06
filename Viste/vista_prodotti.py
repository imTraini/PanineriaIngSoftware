
import os
import datetime
from functools import partial

from PyQt6.QtWidgets import (
    QMainWindow, QTableWidgetItem, QPushButton, QDialog,
    QFormLayout, QLineEdit, QDialogButtonBox, QMessageBox,
    QListWidget, QListWidgetItem
)
from PyQt6.QtWidgets import QAbstractItemView, QHeaderView
from PyQt6.QtCore import Qt
from PyQt6 import uic

from Controller.ProdottoController import ProdottoController
from Model.prodotto import Prodotto
from Model.ingrediente import Ingrediente

class VistaProdotti(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        ui_path = os.path.join(os.path.dirname(__file__), "vista_prodotti.ui")
        uic.loadUi(ui_path, self)

        table = self.tabellaProdotti
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        table.verticalHeader().setVisible(False)
        table.setWordWrap(False)
        table.setTextElideMode(Qt.TextElideMode.ElideRight)
        header = table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        for col in range(table.columnCount()):
            if col != 1:
                header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)
        table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)

        self.searchInput = self.findChild(QLineEdit, "searchInput")
        self.btnCerca    = self.findChild(QPushButton, "btnCerca")
        if self.btnCerca:
            self.btnCerca.clicked.connect(self.cerca_prodotti)

        self.btnAggiungiProdotto.clicked.connect(self.apri_aggiungi_prodotto)
        self.load_prodotti()

    def load_prodotti(self):
        try:
            ctrl = ProdottoController()
            ctrl.refresh_disponibilita()

            prod_model = Prodotto()
            prodotti   = prod_model.leggi_tutti_i_prodotti()
            self.tabellaProdotti.clearContents()
            self.tabellaProdotti.setRowCount(len(prodotti))

            for row, p in enumerate(prodotti):
                self.tabellaProdotti.setItem(row, 0, QTableWidgetItem(str(p.get("id", ""))))
                self.tabellaProdotti.setItem(row, 1, QTableWidgetItem(p.get("nome", "")))
                self.tabellaProdotti.setItem(row, 2, QTableWidgetItem(p.get("descrizione", "")))
                self.tabellaProdotti.setItem(row, 3, QTableWidgetItem(str(p.get("disponibile", ""))))
                ingr_list = ", ".join(i["nome"] for i in p.get("ingredienti", []))
                self.tabellaProdotti.setItem(row, 4, QTableWidgetItem(ingr_list))
                self.tabellaProdotti.setItem(row, 5, QTableWidgetItem(str(p.get("prezzo", ""))))

                btnM = QPushButton("Modifica")
                btnM.clicked.connect(partial(self.apri_modifica_prodotto, p.get("id")))
                self.tabellaProdotti.setCellWidget(row, 6, btnM)

            self.tabellaProdotti.resizeRowsToContents()

        except Exception as e:
            QMessageBox.critical(self, "Errore", f"Errore durante il caricamento: {e}")

    def cerca_prodotti(self):
        query = self.searchInput.text().strip()
        if not query:
            return self.load_prodotti()
        risultati = ProdottoController().ricerca_prodotto_nome(query)
        self.tabellaProdotti.setRowCount(len(risultati))
        for row, p in enumerate(risultati):
            self.tabellaProdotti.setItem(row, 0, QTableWidgetItem(str(p["id"])))
            self.tabellaProdotti.setItem(row, 1, QTableWidgetItem(p["nome"]))
            self.tabellaProdotti.setItem(row, 2, QTableWidgetItem(p["descrizione"]))
            self.tabellaProdotti.setItem(row, 3, QTableWidgetItem(str(p["disponibile"])))
            ingr_list = ", ".join(i["nome"] for i in p.get("ingredienti", []))
            self.tabellaProdotti.setItem(row, 4, QTableWidgetItem(ingr_list))
            self.tabellaProdotti.setItem(row, 5, QTableWidgetItem(str(p["prezzo"])))
            btnM = QPushButton("Modifica")
            btnM.clicked.connect(partial(self.apri_modifica_prodotto, p["id"]))
            self.tabellaProdotti.setCellWidget(row, 6, btnM)

    def apri_aggiungi_prodotto(self):
        d = VistaAggiungiProdotto(self)
        if d.exec() == QDialog.DialogCode.Accepted:
            self.load_prodotti()

    def apri_modifica_prodotto(self, pid):
        d = VistaModificaProdotto(pid, self)
        if d.exec() == QDialog.DialogCode.Accepted:
            self.load_prodotti()


class VistaAggiungiProdotto(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Aggiungi Prodotto")
        layout = QFormLayout(self)
        self.nomeInput = QLineEdit(self)
        self.descInput = QLineEdit(self)
        self.prezzoInput = QLineEdit(self)
        layout.addRow("Nome:", self.nomeInput)
        layout.addRow("Descrizione:", self.descInput)

        self.listaIngredienti = QListWidget(self)
        for ing in Ingrediente().leggi_tutti_gli_ingredienti():
            itm = QListWidgetItem(ing["nome"])
            itm.setFlags(itm.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            itm.setCheckState(Qt.CheckState.Unchecked)
            self.listaIngredienti.addItem(itm)
        layout.addRow("Ingredienti:", self.listaIngredienti)

        layout.addRow("Prezzo:", self.prezzoInput)
        self.buttonBox = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok|QDialogButtonBox.StandardButton.Cancel, self
        )
        self.buttonBox.accepted.connect(self.on_accept)
        self.buttonBox.rejected.connect(self.reject)
        layout.addRow(self.buttonBox)

    def on_accept(self):
        try:
            prezzo = float(self.prezzoInput.text())
        except:
            return QMessageBox.critical(self, "Errore", "Prezzo non valido")
        selected = []
        for i in range(self.listaIngredienti.count()):
            itm = self.listaIngredienti.item(i)
            if itm.checkState() == Qt.CheckState.Checked:
                # prendi il primo match per nome
                o = Ingrediente().ricerca_ingrediente_nome(itm.text())
                if o: selected.append(o[0] if isinstance(o, list) else o)
        ctrl = ProdottoController()
        ctrl.refresh_disponibilita()
        if ctrl.aggiungi_prodotto(
                self.nomeInput.text(), self.descInput.text(),
                True, selected, prezzo
        ):
            self.parent().load_prodotti()
            self.accept()

class VistaModificaProdotto(QDialog):
    def __init__(self, pid, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Modifica Prodotto")
        self.pid = pid
        self.ctrl = ProdottoController()
        prod = Prodotto().ricerca_prodotto_id(pid)
        if not prod:
            QMessageBox.critical(self, "Errore", "Prodotto non trovato")
            self.reject()
            return

        layout = QFormLayout(self)
        self.nomeInput = QLineEdit(prod.nome, self)
        self.descInput = QLineEdit(prod.descrizione, self)
        self.prezzoInput = QLineEdit(str(prod.prezzo), self)
        layout.addRow("Nome:", self.nomeInput)
        layout.addRow("Descrizione:", self.descInput)

        self.listaIngredienti = QListWidget(self)
        all_ing = Ingrediente().leggi_tutti_gli_ingredienti()
        names = [i["nome"] for i in prod.ingredienti]
        for ing in all_ing:
            itm = QListWidgetItem(ing["nome"])
            itm.setFlags(itm.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            itm.setCheckState(Qt.CheckState.Checked if ing["nome"] in names else Qt.CheckState.Unchecked)
            self.listaIngredienti.addItem(itm)
        layout.addRow("Ingredienti:", self.listaIngredienti)

        layout.addRow("Prezzo:", self.prezzoInput)
        self.buttonBox = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok|QDialogButtonBox.StandardButton.Cancel, self
        )
        btnEl = QPushButton("Elimina", self)
        self.buttonBox.addButton(btnEl, QDialogButtonBox.ButtonRole.DestructiveRole)
        self.buttonBox.accepted.connect(self.on_accept)
        self.buttonBox.rejected.connect(self.reject)
        btnEl.clicked.connect(self.on_delete)
        layout.addRow(self.buttonBox)

    def on_accept(self):
        try:
            prezzo = float(self.prezzoInput.text())
        except:
            return QMessageBox.critical(self, "Errore", "Prezzo non valido")
        selected = []
        for i in range(self.listaIngredienti.count()):
            itm = self.listaIngredienti.item(i)
            if itm.checkState() == Qt.CheckState.Checked:
                o = Ingrediente().ricerca_ingrediente_nome(itm.text())
                if o: selected.append(o[0] if isinstance(o, list) else o)

        self.ctrl.refresh_disponibilita()
        if self.ctrl.aggiorna_prodotto(
                self.pid,
                self.nomeInput.text(),
                self.descInput.text(),
                True,
                selected,
                prezzo
        ):
            self.ctrl.refresh_disponibilita()
            self.parent().load_prodotti()
            self.accept()

    def on_delete(self):
        if QMessageBox.question(
                self, "Conferma", "Elimina prodotto?",
                QMessageBox.StandardButton.Yes|QMessageBox.StandardButton.No
        ) == QMessageBox.StandardButton.Yes:
            if self.ctrl.rimuovi_prodotto(self.pid):
                self.parent().load_prodotti()
                self.accept()
