import os
import copy
import datetime
import traceback
import sys
from PyQt6.QtWidgets import QAbstractItemView, QHeaderView
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QMainWindow, QTableWidgetItem, QPushButton, QDialog, QFormLayout,
    QLineEdit, QDialogButtonBox, QMessageBox, QCheckBox, QScrollArea, QWidget,
    QVBoxLayout, QHBoxLayout, QLabel, QGroupBox, QComboBox
)
from PyQt6 import uic
from Controller.OrdineController import OrdineController
from Model.ingrediente import Ingrediente
from Model.ordine import Ordine
from Model.prodotto import Prodotto

# Funzione helper per convertire il campo data in un oggetto datetime per il confronto
def parse_date(d):
    if isinstance(d, str):
        try:
            return datetime.datetime.strptime(d, "%Y-%m-%d %H:%M")
        except ValueError:
            try:
                return datetime.datetime.strptime(d, "%Y-%m-%d")
            except ValueError:
                return d
    elif isinstance(d, datetime.date):
        return datetime.datetime.combine(d, datetime.time())
    else:
        return d

###########################################################################
# Dialog per la visualizzazione degli ingredienti rimossi
###########################################################################
class VistaIngredientiRimossi(QDialog):
    def __init__(self, ingredienti_originali, ingredienti_attuali, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ingredienti Rimossi")
        layout = QVBoxLayout(self)
        removed = self.get_removed_ingredients(ingredienti_originali, ingredienti_attuali)

        if removed:
            layout.addWidget(QLabel("Ingredienti rimossi:"))
            for ing in removed:
                nome = ing.get("nome", "Sconosciuto") if isinstance(ing, dict) else ing.nome
                layout.addWidget(QLabel(nome))
        else:
            layout.addWidget(QLabel("Nessun ingrediente rimosso."))
        btnClose = QPushButton("Chiudi", self)
        btnClose.clicked.connect(self.accept)
        layout.addWidget(btnClose)

    def get_removed_ingredients(self, original, current):
        removed = []
        current_names = {ing.get("nome", "") if isinstance(ing, dict) else ing.nome for ing in current}
        for ing in original:
            name = ing.get("nome", "") if isinstance(ing, dict) else ing.nome
            if name and name not in current_names:
                removed.append(ing)
        return removed

###########################################################################
# Dialog per la modifica degli ingredienti di un prodotto
###########################################################################
class VistaModificaIngredientiProdotto(QDialog):
    def __init__(self, prodotto, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Modifica Ingredienti - {prodotto.nome}")
        self.prodotto = prodotto
        self.layout = QVBoxLayout(self)
        self.layout.addWidget(QLabel("Seleziona gli ingredienti da mantenere:"))

        self.scrollArea = QScrollArea(self)
        self.scrollArea.setWidgetResizable(True)
        self.ingredientContainer = QWidget()
        self.ingredientLayout = QVBoxLayout(self.ingredientContainer)

        self.ingredientCheckboxes = []
        for ing in self.prodotto.ingredienti:
            nome = ing.get("nome", "Sconosciuto") if isinstance(ing, dict) else ing.nome
            cb = QCheckBox(nome, self)
            cb.setChecked(True)
            self.ingredientCheckboxes.append((ing, cb))
            self.ingredientLayout.addWidget(cb)

        self.scrollArea.setWidget(self.ingredientContainer)
        self.layout.addWidget(self.scrollArea)

        self.buttonBox = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel, self)
        self.buttonBox.accepted.connect(self.on_accept)
        self.buttonBox.rejected.connect(self.reject)
        self.layout.addWidget(self.buttonBox)

    def on_accept(self):
        new_ingredient_list = [ing for ing, cb in self.ingredientCheckboxes if cb.isChecked()]
        self.prodotto.ingredienti = new_ingredient_list
        self.prodotto.modificato = True
        self.accept()

###########################################################################
# Widget per i prodotti disponibili (per aggiungere al carrello)
###########################################################################
class ProductAvailableWidget(QWidget):
    def __init__(self, prod_data, add_callback, parent=None):
        super().__init__(parent)
        self.add_callback = add_callback
        self.layout = QHBoxLayout(self)

        # Crea l'oggetto Prodotto
        self.original_prod = Prodotto(
            id=prod_data["id"],
            nome=prod_data["nome"],
            descrizione=prod_data["descrizione"],
            disponibile=prod_data["disponibile"],
            ingredienti=prod_data["ingredienti"],
            prezzo=prod_data["prezzo"]
        )
        self.original_prod.modificato = False

        # Label delle info
        self.lblInfo = QLabel(f'{self.original_prod.nome} - €{self.original_prod.prezzo:.2f}', self)
        self.layout.addWidget(self.lblInfo)

        # Pulsante Aggiungi
        self.btnAdd = QPushButton("+", self)
        self.btnAdd.setToolTip("Aggiungi prodotto al carrello")
        self.btnAdd.setMinimumWidth(30)
        # Disabilita se non disponibile
        if not self.original_prod.disponibile:
            self.btnAdd.setEnabled(False)
            self.btnAdd.setToolTip("Non disponibile")
            self.setStyleSheet("""
                    background-color: #222222;   
                """)
        self.layout.addWidget(self.btnAdd)
        self.btnAdd.clicked.connect(self.on_add_clicked)

        # Pulsante Modifica Ingredienti
        self.btnModify = QPushButton("Modifica Ingredienti", self)
        self.btnModify.setToolTip("Modifica ingredienti per questo prodotto")
        self.layout.addWidget(self.btnModify)
        self.btnModify.clicked.connect(self.on_modify_clicked)

    def on_add_clicked(self):
        if not self.btnAdd.isEnabled():
            return
        ing_model = Ingrediente()
        ing_ids = [
            ing["id"] if isinstance(ing, dict) else ing.id
            for ing in self.original_prod.ingredienti
        ]
        for iid in ing_ids:
            if ing_model.get_quantita(iid) < 1:
                QMessageBox.warning(
                    self,
                    "Non disponibile",
                    f"Ingredienti esauriti per {self.original_prod.nome}."
                )
                return

        prod_copy = copy.deepcopy(self.original_prod)
        prod_copy.quantita = 1
        self.add_callback(prod_copy)


    def on_modify_clicked(self):
        prod_copy = copy.deepcopy(self.original_prod)
        prod_copy.quantita = 1
        prod_copy.ingredienti_originali = copy.deepcopy(self.original_prod.ingredienti)
        dialog = VistaModificaIngredientiProdotto(prod_copy)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.add_callback(prod_copy)


###########################################################################
# Widget per ogni elemento del carrello
###########################################################################
class CartItemWidget(QWidget):
    def __init__(self, product, update_callback, remove_callback, parent=None):
        super().__init__(parent)
        self.product = product
        self.update_callback = update_callback
        self.remove_callback = remove_callback
        self.layout = QHBoxLayout(self)

        mod_text = " (modificato)" if getattr(self.product, "modificato", False) else ""
        self.lblInfo = QLabel(f'{self.product.nome}{mod_text} - €{self.product.prezzo:.2f}', self)
        self.layout.addWidget(self.lblInfo)

        self.btnMinus = QPushButton("-", self)
        self.layout.addWidget(self.btnMinus)
        self.btnMinus.clicked.connect(self.decrease_quantity)

        self.lblQuantita = QLabel(str(self.product.quantita), self)
        self.layout.addWidget(self.lblQuantita)

        self.btnPlus = QPushButton("+", self)
        self.layout.addWidget(self.btnPlus)
        self.btnPlus.clicked.connect(self.increase_quantity)

        self.btnRemove = QPushButton("Rimuovi", self)
        self.layout.addWidget(self.btnRemove)
        self.btnRemove.clicked.connect(self.remove_item)

        if getattr(self.product, "modificato", False):
            self.btnViewRemoved = QPushButton("Visualizza Ingredienti Rimossi", self)
            self.layout.addWidget(self.btnViewRemoved)
            self.btnViewRemoved.clicked.connect(self.view_removed_ingredients)

    def increase_quantity(self):
        ing_model = Ingrediente()
        # prendo tutti gli id degli ingredienti di questo prodotto
        ing_ids = [
            ing["id"] if isinstance(ing, dict) else ing.id
            for ing in self.product.ingredienti
        ]
        # per ognuno, verifica stock residuo
        for iid in ing_ids:
            stock = ing_model.get_quantita(iid)
            if self.product.quantita + 1 > stock:
                QMessageBox.warning(
                    self,
                    "Attenzione",
                    f"Non puoi aggiungere più di {stock} unità di {self.product.nome}."
                )
                return  # fermo tutto e non aumento
        # se passo il check, procedo
        self.product.quantita += 1
        self.lblQuantita.setText(str(self.product.quantita))
        self.update_callback()

    def decrease_quantity(self):
        if self.product.quantita > 1:
            self.product.quantita -= 1
            self.lblQuantita.setText(str(self.product.quantita))
            self.update_callback()
        else:
            self.remove_item()

    def remove_item(self):
        self.remove_callback(self.product)

    def view_removed_ingredients(self):
        if not getattr(self.product, "ingredienti_originali", None):
            QMessageBox.information(self, "Info", "Nessun dato originale disponibile per questo prodotto.")
            return
        dialog = VistaIngredientiRimossi(self.product.ingredienti_originali, self.product.ingredienti, self)
        dialog.exec()

###########################################################################
# Vista per l'aggiunta di un ordine (con carrello)
###########################################################################
class VistaAggiungiOrdine(QDialog):
    def __init__(self, parent=None):
        super(VistaAggiungiOrdine, self).__init__(parent)
        self.setWindowTitle("Aggiungi Ordine")

        # carrello + reserved ingredients
        self.cart = {}  # key=(id,modificato) -> Prodotto
        self.reserved_ingredients = {}  # { ingrediente_id: qty_totale }

        main_layout = QVBoxLayout(self)

        # FORM tavolo
        form_layout = QFormLayout()
        self.tavoloInput = QLineEdit(self)
        form_layout.addRow("Tavolo:", self.tavoloInput)
        main_layout.addLayout(form_layout)

        # PRODOTTI DISPONIBILI
        group_available = QGroupBox("Prodotti Disponibili")
        available_layout = QVBoxLayout(group_available)
        self.availableContainer = QWidget()
        self.availableLayout = QVBoxLayout(self.availableContainer)

        prod_model = Prodotto()
        prodotti_salvati = prod_model.leggi_tutti_i_prodotti()
        for prod in prodotti_salvati:
            widget = ProductAvailableWidget(prod, self.add_to_cart, self)
            self.availableLayout.addWidget(widget)

        scroll_available = QScrollArea()
        scroll_available.setWidgetResizable(True)
        scroll_available.setWidget(self.availableContainer)
        available_layout.addWidget(scroll_available)
        main_layout.addWidget(group_available)


        group_cart = QGroupBox("Carrello")
        cart_layout = QVBoxLayout(group_cart)
        self.cartContainer = QWidget()
        self.cartLayout = QVBoxLayout(self.cartContainer)
        scroll_cart = QScrollArea()
        scroll_cart.setWidgetResizable(True)
        scroll_cart.setWidget(self.cartContainer)
        cart_layout.addWidget(scroll_cart)
        main_layout.addWidget(group_cart)


        self.buttonBox = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel, self)
        self.buttonBox.button(QDialogButtonBox.StandardButton.Cancel).setText("Annulla")
        self.buttonBox.accepted.connect(self.on_accept)
        self.buttonBox.rejected.connect(self.reject)
        main_layout.addWidget(self.buttonBox)

        self.update_cart_display()


    def add_to_cart(self, product):
        ing_model = Ingrediente()

        # 1) temp = riservato + carrello + nuovo
        temp = self.reserved_ingredients.copy()
        for prod in self.cart.values():
            for ing in prod.ingredienti:
                iid = ing["id"] if isinstance(ing, dict) else ing.id
                temp[iid] = temp.get(iid, 0) + prod.quantita
        for ing in product.ingredienti:
            iid = ing["id"] if isinstance(ing, dict) else ing.id
            temp[iid] = temp.get(iid, 0) + product.quantita

        # 2) controllo vs stock reale
        for iid, req_qty in temp.items():
            if req_qty > ing_model.get_quantita(iid):
                QMessageBox.warning(
                    self,
                    "Stock insufficiente",
                    f"Non puoi aggiungere {product.quantita}× {product.nome}\n"
                    f"Servono {req_qty}, ma ne hai solo {ing_model.get_quantita(iid)}."
                )
                return

        # 3) se ok, aggiorno carrello + riservati
        key = (product.id, getattr(product, "modificato", False))
        if key in self.cart:
            self.cart[key].quantita += product.quantita
        else:
            self.cart[key] = product

        self.reserved_ingredients = temp
        self.update_cart_display()


    def remove_from_cart(self, product):
        key = (product.id, getattr(product, "modificato", False))
        if key in self.cart:
            for ing in product.ingredienti:
                iid = ing["id"] if isinstance(ing, dict) else ing.id
                self.reserved_ingredients[iid] -= product.quantita
                if self.reserved_ingredients[iid] <= 0:
                    del self.reserved_ingredients[iid]
            del self.cart[key]
        self.update_cart_display()


    def on_cart_updated(self):
        # ricostruisci reserved_ingredients da zero
        self.reserved_ingredients = {}
        for product in self.cart.values():
            for ing in product.ingredienti:
                iid = ing["id"] if isinstance(ing, dict) else ing.id
                self.reserved_ingredients[iid] = (
                        self.reserved_ingredients.get(iid, 0) + product.quantita
                )
        self.update_cart_display()


    def update_cart_display(self):

        while self.cartLayout.count():
            item = self.cartLayout.takeAt(0)
            w = item.widget()
            if w: w.deleteLater()


        for key, product in self.cart.items():
            cw = CartItemWidget(product, self.on_cart_updated, self.remove_from_cart)
            self.cartLayout.addWidget(cw)


    def on_accept(self):
        tavolo = self.tavoloInput.text().strip()
        if not tavolo:
            QMessageBox.critical(self, "Errore", "Il campo tavolo non può essere vuoto.")
            return
        if not self.cart:
            QMessageBox.critical(self, "Errore", "Carrello vuoto. Aggiungi almeno un prodotto.")
            return

        prodotti_selezionati = list(self.cart.values())
        totale = sum(prod.prezzo * prod.quantita for prod in prodotti_selezionati)
        stato = "in preparazione"
        pagamento = False
        ordine_model = Ordine()
        ordini = ordine_model.leggi_tutti_ordini()
        new_id = max(o["id"] for o in ordini) + 1 if ordini else 1
        data = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        controller = OrdineController()
        try:
            if controller.aggiungi_ordine(
                    id=new_id,
                    data=data,
                    importo=totale,
                    pagamento=pagamento,
                    prodotti=prodotti_selezionati,
                    stato=stato,
                    tavolo=tavolo
            ):
                self.accept()
        except Exception:
            traceback.print_exc(file=sys.stderr)
            QMessageBox.critical(self, "Errore interno",
                                 "Qualcosa è andato storto:\n" + traceback.format_exc())


###########################################################################
# Vista per la modifica di un ordine esistente (con carrello)
###########################################################################
class VistaModificaOrdine(QDialog):
    def __init__(self, ordine_id, parent=None):
        super(VistaModificaOrdine, self).__init__(parent)
        self.setWindowTitle("Modifica Ordine")
        self.cart = {}

        ordine_model = Ordine()
        ord_obj = ordine_model.ricerca_ordine_id(ordine_id)
        if ord_obj is None:
            QMessageBox.critical(self, "Errore", "Ordine non trovato.")
            self.reject()
            return

        # salvo lo stato originale per il check
        self.original_state = ord_obj.stato.lower()
        self.ordine_id = ordine_id

        main_layout = QVBoxLayout(self)

        # Form tavolo + stato
        form_layout = QFormLayout()
        self.tavoloInput = QLineEdit(self)
        self.tavoloInput.setText(str(ord_obj.tavolo))
        form_layout.addRow("Tavolo:", self.tavoloInput)

        self.statoCombo = QComboBox(self)
        self.statoCombo.addItems(["in preparazione", "pronto", "pagato"])
        current_state = self.original_state
        if current_state in ["in preparazione", "pronto", "pagato"]:
            self.statoCombo.setCurrentText(current_state)
        else:
            self.statoCombo.setCurrentText("in preparazione")
        form_layout.addRow("Stato:", self.statoCombo)

        main_layout.addLayout(form_layout)

        # Carico i prodotti già presenti nell'ordine
        for prod in ord_obj.prodotti:
            if isinstance(prod, dict):
                p = Prodotto(
                    id=prod["id"],
                    nome=prod["nome"],
                    descrizione=prod["descrizione"],
                    disponibile=prod["disponibile"],
                    ingredienti=prod["ingredienti"],
                    prezzo=prod["prezzo"]
                )
                p.quantita = prod.get("quantita", 1)
                p.modificato = prod.get("modificato", False)
                if p.modificato:
                    p.ingredienti_originali = prod.get("ingredienti_originali", copy.deepcopy(p.ingredienti))
            else:
                p = prod
            key = (p.id, getattr(p, "modificato", False))
            if key in self.cart:
                self.cart[key].quantita += p.quantita
            else:
                self.cart[key] = p

        # Prodotti disponibili
        group_available = QGroupBox("Prodotti Disponibili")
        available_layout = QVBoxLayout(group_available)
        self.availableContainer = QWidget()
        self.availableLayout = QVBoxLayout(self.availableContainer)
        prod_model = Prodotto()
        prodotti_salvati = prod_model.leggi_tutti_i_prodotti()
        for prod in prodotti_salvati:
            widget = ProductAvailableWidget(prod, self.add_to_cart, self)
            self.availableLayout.addWidget(widget)
        scroll_available = QScrollArea()
        scroll_available.setWidgetResizable(True)
        scroll_available.setWidget(self.availableContainer)
        available_layout.addWidget(scroll_available)
        main_layout.addWidget(group_available)


        group_cart = QGroupBox("Carrello")
        cart_layout = QVBoxLayout(group_cart)
        self.cartContainer = QWidget()
        self.cartLayout = QVBoxLayout(self.cartContainer)
        scroll_cart = QScrollArea()
        scroll_cart.setWidgetResizable(True)
        scroll_cart.setWidget(self.cartContainer)
        cart_layout.addWidget(scroll_cart)
        main_layout.addWidget(group_cart)


        self.buttonBox = QDialogButtonBox(self)
        btnOk = self.buttonBox.addButton(QDialogButtonBox.StandardButton.Ok)
        btnCancel = self.buttonBox.addButton(QDialogButtonBox.StandardButton.Cancel)
        btnDelete = QPushButton("Elimina", self)
        self.buttonBox.addButton(btnDelete, QDialogButtonBox.ButtonRole.ActionRole)

        btnCancel.setText("Annulla")
        btnDelete.clicked.connect(self.elimina_ordine)
        btnOk.clicked.connect(self.on_accept)
        self.buttonBox.rejected.connect(self.reject)
        main_layout.addWidget(self.buttonBox)

        self.update_cart_display()

    def add_to_cart(self, product):
        key = (product.id, getattr(product, "modificato", False))
        if key in self.cart:
            self.cart[key].quantita += product.quantita
        else:
            self.cart[key] = product
        self.update_cart_display()

    def remove_from_cart(self, product):
        key = (product.id, getattr(product, "modificato", False))
        if key in self.cart:
            del self.cart[key]
        self.update_cart_display()

    def update_cart_display(self):
        while self.cartLayout.count():
            item = self.cartLayout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
        for key, product in self.cart.items():
            cart_item_widget = CartItemWidget(product, self.on_cart_updated, self.remove_from_cart)
            self.cartLayout.addWidget(cart_item_widget)

    def on_cart_updated(self):
        pass

    def on_accept(self):
        tavolo = self.tavoloInput.text().strip()
        if not tavolo:
            QMessageBox.critical(self, "Errore", "Il campo tavolo non può essere vuoto.")
            return
        if not self.cart:
            QMessageBox.critical(self, "Errore", "Carrello vuoto. Aggiungi almeno un prodotto.")
            return

        prodotti_selezionati = list(self.cart.values())
        totale = sum(prod.prezzo * prod.quantita for prod in prodotti_selezionati)


        selected_state = self.statoCombo.currentText()

        if self.original_state == "pronto" and selected_state.lower() != "pagato":
            stato = "in preparazione"
        else:
            stato = selected_state

        pagamento = True if stato.lower() == "pagato" else False
        data = datetime.datetime.now().strftime("%Y-%m-%d %H:%M") if pagamento else None

        controller = OrdineController()
        try:
            if controller.aggiorna_ordine(
                    id=self.ordine_id,
                    data=data,
                    importo=totale,
                    pagamento=pagamento,
                    prodotti=prodotti_selezionati,
                    stato=stato,
                    tavolo=tavolo
            ):
                self.accept()
        except Exception:
            traceback.print_exc(file=sys.stderr)
            QMessageBox.critical(self, "Errore interno",
                                 "Qualcosa è andato storto:\n" + traceback.format_exc())

    def elimina_ordine(self):
        confirm = QMessageBox.question(self, "Conferma Eliminazione",
                                       "Sei sicuro di voler eliminare questo ordine?",
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:
            controller = OrdineController()
            try:
                if controller.rimuovi_ordine(self.ordine_id):
                    QMessageBox.information(self, "Eliminato", "Ordine eliminato correttamente.")
                    self.accept()
            except Exception:
                traceback.print_exc(file=sys.stderr)
                QMessageBox.critical(self, "Errore interno",
                                     "Qualcosa è andato storto:\n" + traceback.format_exc())


###########################################################################
# Vista principale degli ordini
###########################################################################
class VistaOrdini(QMainWindow):
    def __init__(self, parent=None):
        super(VistaOrdini, self).__init__(parent)
        ui_path = os.path.join(os.path.dirname(__file__), "vista_ordini.ui")
        try:
            uic.loadUi(ui_path, self)
        except Exception as e:
            self.setWindowTitle("Vista Ordini")
            QMessageBox.warning(self, "Attenzione", "File UI non trovato. Assicurati che 'vista_ordini.ui' esista.")
        self.tabellaOrdini.setHorizontalHeaderLabels(
            ["ID", "Data", "Totale", "Pagamento", "Prodotti", "Stato", "Tavolo", "Azioni"]
        )
        self.tabellaOrdini.verticalHeader().setVisible(False)

        self.tabellaOrdini.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabellaOrdini.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabellaOrdini.setWordWrap(False)
        self.tabellaOrdini.setTextElideMode(Qt.TextElideMode.ElideRight)

        # CONFIGURAZIONE RESIZE
        header = self.tabellaOrdini.horizontalHeader()
        for col in range(self.tabellaOrdini.columnCount()):
            if col in (1, 5, 7):
                header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
            else:
                header.setSectionResizeMode(col, QHeaderView.ResizeMode.Stretch)



        # Altezza righe dinamica
        self.tabellaOrdini.verticalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        self.btnAggiungiOrdine.clicked.connect(self.apri_aggiungi_ordine)
        self.load_ordini()

    def load_ordini(self):
        ordine_model = Ordine()
        ordini = ordine_model.leggi_tutti_ordini()
        # Filtra gli ordini non pagati
        unpaid = [o for o in ordini if not o.get("pagamento", False)]
        # Filtra gli ordini pagati e ordina per data (dal più recente al meno recente)
        paid = sorted([o for o in ordini if o.get("pagamento", False)],
                      key=lambda x: parse_date(x["data"]), reverse=True)

        # Calcola il numero totale di righe:
        # Se esistono ordini pagati, aggiungi una riga separatrice.
        total_rows = len(unpaid) + (1 if paid else 0) + len(paid)

        self.tabellaOrdini.setRowCount(0)
        self.tabellaOrdini.setRowCount(total_rows)
        row = 0

        # Inserisci gli ordini non pagati
        for o in unpaid:
            id_item = QTableWidgetItem(str(o["id"]))
            data_item = QTableWidgetItem(str(o["data"]))
            totale = 0.0
            for prod in o["prodotti"]:
                if isinstance(prod, dict):
                    # Moltiplica prezzo per quantità (default 1 se non presente)
                    totale += float(prod.get("prezzo", 0.0)) * float(prod.get("quantita", 1))
                else:
                    totale += float(prod.prezzo) * prod.quantita
            totale_item = QTableWidgetItem(f"{totale:.2f}")
            pagamento_item = QTableWidgetItem("Pagato" if o["pagamento"] else "Non Pagato")
            prodotti_nomi = []
            for prod in o["prodotti"]:
                if isinstance(prod, dict):
                    prodotti_nomi.append(prod.get("nome", ""))
                else:
                    prodotti_nomi.append(prod.nome)
            prodotti_item = QTableWidgetItem(", ".join(prodotti_nomi))
            stato_item = QTableWidgetItem(o["stato"])
            tavolo_item = QTableWidgetItem(str(o["tavolo"]))

            self.tabellaOrdini.setItem(row, 0, id_item)
            self.tabellaOrdini.setItem(row, 1, data_item)
            self.tabellaOrdini.setItem(row, 2, totale_item)
            self.tabellaOrdini.setItem(row, 3, pagamento_item)
            self.tabellaOrdini.setItem(row, 4, prodotti_item)
            self.tabellaOrdini.setItem(row, 5, stato_item)
            self.tabellaOrdini.setItem(row, 6, tavolo_item)

            btnModifica = QPushButton("Modifica")
            btnModifica.clicked.connect(lambda checked, id=o["id"]: self.apri_modifica_ordine(id))
            self.tabellaOrdini.setCellWidget(row, 7, btnModifica)
            row += 1

        # Inserisci una riga separatrice se esistono ordini pagati
        if paid:
            separator = QTableWidgetItem("Ordini Pagati")
            separator.setTextAlignment(0x0004 | 0x0080)  # AlignCenter, AlignVCenter
            self.tabellaOrdini.setSpan(row, 0, 1, self.tabellaOrdini.columnCount())
            self.tabellaOrdini.setItem(row, 0, separator)
            row += 1

        # Inserisci gli ordini pagati
        for o in paid:
            id_item = QTableWidgetItem(str(o["id"]))
            data_item = QTableWidgetItem(str(o["data"]))
            totale = 0.0
            for prod in o["prodotti"]:
                if isinstance(prod, dict):
                    totale += float(prod.get("prezzo", 0.0)) * float(prod.get("quantita", 1))
                else:
                    totale += float(prod.prezzo) * prod.quantita
            totale_item = QTableWidgetItem(f"{totale:.2f}")
            pagamento_item = QTableWidgetItem("Pagato")
            prodotti_nomi = []
            for prod in o["prodotti"]:
                if isinstance(prod, dict):
                    prodotti_nomi.append(prod.get("nome", ""))
                else:
                    prodotti_nomi.append(prod.nome)
            prodotti_item = QTableWidgetItem(", ".join(prodotti_nomi))
            stato_item = QTableWidgetItem(o["stato"])
            tavolo_item = QTableWidgetItem(str(o["tavolo"]))

            self.tabellaOrdini.setItem(row, 0, id_item)
            self.tabellaOrdini.setItem(row, 1, data_item)
            self.tabellaOrdini.setItem(row, 2, totale_item)
            self.tabellaOrdini.setItem(row, 3, pagamento_item)
            self.tabellaOrdini.setItem(row, 4, prodotti_item)
            self.tabellaOrdini.setItem(row, 5, stato_item)
            self.tabellaOrdini.setItem(row, 6, tavolo_item)

            btnModifica = QPushButton("Modifica")
            btnModifica.clicked.connect(lambda checked, id=o["id"]: self.apri_modifica_ordine(id))
            self.tabellaOrdini.setCellWidget(row, 7, btnModifica)
            row += 1

        if total_rows == 0:
            QMessageBox.information(self, "Info", "Nessun ordine da visualizzare.")

        self.tabellaOrdini.resizeRowsToContents()


    def apri_aggiungi_ordine(self):
        dialog = VistaAggiungiOrdine()
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_ordini()

    def apri_modifica_ordine(self, ordine_id):
        dialog = VistaModificaOrdine(ordine_id)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_ordini()
