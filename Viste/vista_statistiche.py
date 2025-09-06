import os
from PyQt6.QtWidgets import (
    QMainWindow, QMessageBox, QListWidgetItem
)
from PyQt6 import uic
from collections import defaultdict
from Model.ordine import Ordine
from Viste.vista_scelta_economia import VistaSceltaEconomia

class VistaStatisticheProdotti(QMainWindow):
    def __init__(self, parent=None):
        super(VistaStatisticheProdotti, self).__init__(parent)


        ui_path = os.path.join(os.path.dirname(__file__), "vista_statistiche.ui")
        uic.loadUi(ui_path, self)

        self.setWindowTitle("Statistiche Prodotti")


        self.listaPiuVenduti = self.findChild(type(self.listaPiuVenduti), "listaPiuVenduti")
        self.listaMenoVenduti = self.findChild(type(self.listaMenoVenduti), "listaMenoVenduti")
        self.btnBack = self.findChild(type(self.btnBack), "btnBack")

        # Popola dati
        self.prodotti_venduti = self.calcola_statistiche()
        piu_venduti, meno_venduti = self.top_flop_prodotti()
        self.mostra_dati(self.listaPiuVenduti, piu_venduti)
        self.mostra_dati(self.listaMenoVenduti, meno_venduti)


        self.btnBack.clicked.connect(self.onBack)

    def calcola_statistiche(self):
        statistiche = defaultdict(int)
        ordine_model = Ordine()
        lista_ordini = ordine_model.leggi_tutti_ordini()

        if not lista_ordini:
            QMessageBox.warning(self, "Attenzione", "Nessun ordine trovato.")
            return statistiche

        for ordine in lista_ordini:
            for prodotto in ordine["prodotti"]:
                nome = prodotto.get("nome", "Sconosciuto") if isinstance(prodotto, dict) else prodotto.nome
                quantita = prodotto.get("quantita", 1) if isinstance(prodotto, dict) else prodotto.quantita
                statistiche[nome] += quantita
        return statistiche

    def top_flop_prodotti(self):
        items = sorted(self.prodotti_venduti.items(), key=lambda x: x[1], reverse=True)
        piu_venduti = items[:5]
        meno_venduti = (items[-5:] if len(items) > 5 else items[::-1])
        meno_venduti.reverse()
        return piu_venduti, meno_venduti

    def mostra_dati(self, lista_widget, dati):
        lista_widget.clear()
        for nome, qty in dati:
            item = QListWidgetItem(f"{nome} — {qty} venduti")
            lista_widget.addItem(item)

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
