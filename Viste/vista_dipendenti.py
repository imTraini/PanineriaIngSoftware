from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QLineEdit, QDialogButtonBox,
    QMainWindow, QTableWidgetItem, QMessageBox, QAbstractItemView,
    QStyledItemDelegate, QHeaderView
)
from PyQt6 import uic
from PyQt6.QtCore import Qt
import os
import re
from Controller.AmministratoreController import AmministratoreController


class NoElideDelegate(QStyledItemDelegate):

    def paint(self, painter, option, index):
        option.textElideMode = Qt.TextElideMode.ElideNone
        super().paint(painter, option, index)


class VistaDipendenti(QMainWindow):
    """
    Finestra principale per la gestione dei dipendenti.
    Consente di aggiungere, modificare, eliminare dipendenti e aprire la gestione delle buste paga.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        # Carica UI
        ui_path = os.path.join(os.path.dirname(__file__), "vista_dipendenti.ui")
        uic.loadUi(ui_path, self)

        # Configura tabella
        header = self.tabellaDipendenti.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        header.setTextElideMode(Qt.TextElideMode.ElideNone)
        self.tabellaDipendenti.setItemDelegate(NoElideDelegate(self.tabellaDipendenti))
        self.tabellaDipendenti.verticalHeader().setVisible(False)
        self.tabellaDipendenti.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabellaDipendenti.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabellaDipendenti.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)

        # ID del dipendente selezionato
        self.current_dip_id = None
        self.tabellaDipendenti.selectionModel().selectionChanged.connect(self.onSelectionChanged)

        # Controller
        self.controller = AmministratoreController()
        self.controller.login("Nammi", "Pammi")

        # Carica dati iniziali
        self.load_dipendenti()

        # Pulsanti
        self.btnAggiungi.clicked.connect(self.onAggiungiDipendente)
        self.btnModifica.clicked.connect(self.onModificaDipendente)
        self.btnElimina.clicked.connect(self.onEliminaDipendente)
        self.btnAggiungiBusta.setText("Buste Paghe")
        self.btnAggiungiBusta.clicked.connect(self.onGestioneBustePaga)

    def onSelectionChanged(self, selected, deselected):
        """
        Aggiorna l'ID del dipendente selezionato quando cambia selezione.
        """
        indexes = selected.indexes()
        if indexes:
            row = indexes[0].row()
            item = self.tabellaDipendenti.item(row, 0)
            self.current_dip_id = int(item.text()) if item else None
        else:
            self.current_dip_id = None

    def load_dipendenti(self):
        """
        Carica la lista dei dipendenti nella tabella.
        """
        dipendenti = self.controller.lista_dipendenti
        self.tabellaDipendenti.setRowCount(0)
        if not dipendenti:
            return

        self.tabellaDipendenti.setRowCount(len(dipendenti))
        for row, dip in enumerate(dipendenti):
            dati = dip.get_dati_personali()
            self.tabellaDipendenti.setItem(row, 0, QTableWidgetItem(str(dati.get("id"))))
            self.tabellaDipendenti.setItem(row, 1, QTableWidgetItem(dati.get("nome", "")))
            self.tabellaDipendenti.setItem(row, 2, QTableWidgetItem(dati.get("contatti", "")))
            self.tabellaDipendenti.setItem(row, 3, QTableWidgetItem(str(dati.get("ore_svolte", 0))))
            self.tabellaDipendenti.setItem(row, 4, QTableWidgetItem(dati.get("ruolo_dipendente", "")))

    def onAggiungiDipendente(self):
        """
        Apre dialog per aggiungere un nuovo dipendente.
        """
        next_id = self.controller.get_next_id()
        dialog = self.DipendenteDialog(self, next_id=next_id)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            nuovo = self.controller.aggiungi_dipendente(
                data["nome"], data["contatti"], data["ore_svolte"], data["ruolo"]
            )
            if nuovo:
                QMessageBox.information(
                    self, "Aggiungi Dipendente",
                    f"Dipendente '{nuovo.nome}' aggiunto con ID {nuovo.id_dipendente}."
                )
                self.load_dipendenti()

    def onModificaDipendente(self):
        """
        Modifica il dipendente selezionato, mostrando solo nome e ID nella conferma.
        """
        if self.current_dip_id is None:
            QMessageBox.warning(self, "Modifica Dipendente", "Seleziona un dipendente prima di modificare.")
            return

        dip = self.controller.get_dipendente(self.current_dip_id)
        if not dip:
            QMessageBox.warning(self, "Modifica Dipendente", "Dipendente non trovato.")
            return

        dialog = self.DipendenteDialog(self, dipendente=dip)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            conferma = QMessageBox.question(
                self,
                "Conferma Modifica",
                f"Sei sicuro di voler modificare il dipendente '{dip.nome}' (ID {dip.id_dipendente})?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if conferma == QMessageBox.StandardButton.Yes:
                successo = self.controller.aggiorna_dipendente(
                    self.current_dip_id,
                    nuovo_nome=data["nome"],
                    nuovo_contatti=data["contatti"],
                    nuove_ore=data["ore_svolte"],
                    nuovo_ruolo=data["ruolo"]
                )
                if successo:
                    QMessageBox.information(
                        self,
                        "Aggiorna Dipendente",
                        f"Dipendente '{dip.nome}' (ID {dip.id_dipendente}) aggiornato con successo."
                    )
                    self.load_dipendenti()
                else:
                    QMessageBox.warning(self, "Aggiorna Dipendente", "Impossibile aggiornare il dipendente.")

    def onEliminaDipendente(self):
        """
        Elimina il dipendente selezionato, mostrando solo nome e ID nella conferma.
        """
        if self.current_dip_id is None:
            QMessageBox.warning(self, "Elimina Dipendente", "Seleziona un dipendente prima di eliminare.")
            return

        dip = self.controller.get_dipendente(self.current_dip_id)
        if not dip:
            QMessageBox.warning(self, "Elimina Dipendente", "Dipendente non trovato.")
            return

        conferma = QMessageBox.question(
            self,
            "Conferma Eliminazione",
            f"Sei sicuro di voler eliminare il dipendente '{dip.nome}' (ID {dip.id_dipendente})?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if conferma == QMessageBox.StandardButton.Yes:
            if self.controller.elimina_dipendente(self.current_dip_id):
                QMessageBox.information(
                    self,
                    "Elimina Dipendente",
                    f"Dipendente '{dip.nome}' (ID {dip.id_dipendente}) eliminato con successo."
                )
                self.load_dipendenti()
            else:
                QMessageBox.warning(self, "Elimina Dipendente", "Impossibile eliminare il dipendente.")



    def onGestioneBustePaga(self):
        """
        Apre la vista delle buste paga per il dipendente selezionato.
        """
        if self.current_dip_id is None:
            QMessageBox.warning(self, "Buste Paghe", "Seleziona un dipendente prima di gestire le buste paga.")
            return

        dip = self.controller.get_dipendente(self.current_dip_id)
        if not dip:
            QMessageBox.warning(self, "Buste Paghe", "Dipendente non trovato.")
            return

        from Viste.vista_busta_paga import VistaBustePaga
        self.vista_buste = VistaBustePaga(dip, parent=self)
        self.vista_buste.show()


    class DipendenteDialog(QDialog):
        """
        Dialog per aggiungere o modificare i dati di un dipendente.
        """
        def __init__(self, parent=None, dipendente=None, next_id=None):
            super().__init__(parent)
            self.setWindowTitle("Aggiungi/Modifica Dipendente")
            layout = QVBoxLayout(self)
            form = QFormLayout()

            self.id_edit = QLineEdit(self)
            self.nome_edit = QLineEdit(self)
            self.contatti_edit = QLineEdit(self)
            self.ore_edit = QLineEdit(self)
            self.ruolo_edit = QLineEdit(self)

            form.addRow("ID:", self.id_edit)
            form.addRow("Nome:", self.nome_edit)
            form.addRow("Contatti:", self.contatti_edit)
            form.addRow("Ore Svolte:", self.ore_edit)
            form.addRow("Ruolo:", self.ruolo_edit)
            layout.addLayout(form)

            self.button_box = QDialogButtonBox(
                QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel,
                parent=self
            )
            self.button_box.accepted.connect(self.on_accept)
            self.button_box.rejected.connect(self.reject)
            layout.addWidget(self.button_box)

            if dipendente:
                self._populate(dipendente)
            else:
                if next_id is not None:
                    self.id_edit.setText(str(next_id))
                self.id_edit.setReadOnly(True)

        def _populate(self, dipendente):
            self.id_edit.setText(str(dipendente.id_dipendente))
            self.id_edit.setReadOnly(True)
            self.nome_edit.setText(dipendente.nome)
            self.contatti_edit.setText(dipendente.contatti)
            self.ore_edit.setText(str(dipendente.ore_svolte))
            self.ruolo_edit.setText(dipendente.ruolo_dipendente)

        def on_accept(self):
            # Validazione campi
            nome = self.nome_edit.text().strip()
            if not nome or re.search(r"\d", nome):
                QMessageBox.critical(self, "Errore di input", "Il campo Nome deve contenere solo lettere e non può essere vuoto.")
                return

            contatti = self.contatti_edit.text().strip()
            if not contatti:
                QMessageBox.critical(self, "Errore di input", "Il campo Contatti non può essere vuoto.")
                return

            try:
                ore = int(self.ore_edit.text())
                if ore < 0:
                    raise ValueError
            except ValueError:
                QMessageBox.critical(self, "Errore di input", "Il campo Ore Svolte deve essere un intero positivo.")
                return

            ruolo = self.ruolo_edit.text().strip()
            if not ruolo or not re.fullmatch(r"[A-Za-zÀ-ÖØ-öø-ÿ\s]+", ruolo):
                QMessageBox.critical(self, "Errore di input", "Il campo Ruolo può contenere solo lettere e spazi.")
                return

            self.accept()

        def get_data(self):
            return {
                "id_dipendente": int(self.id_edit.text()) if self.id_edit.text().isdigit() else None,
                "nome": self.nome_edit.text().strip(),
                "contatti": self.contatti_edit.text().strip(),
                "ore_svolte": int(self.ore_edit.text()) if self.ore_edit.text().isdigit() else 0,
                "ruolo": self.ruolo_edit.text().strip()
            }
