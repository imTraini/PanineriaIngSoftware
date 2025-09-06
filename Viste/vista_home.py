from datetime import datetime
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QDialog, QVBoxLayout, QPushButton, QGridLayout
from PyQt6 import uic


class VistaHome(QMainWindow):
    def __init__(self, role, parent=None):
        super().__init__(parent)
        uic.loadUi('Viste/vista_home.ui', self)

        self.role = role.lower()


        giorni_settimana = [
            "Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"
        ]
        mesi = [
            "Gennaio", "Febbraio", "Marzo", "Aprile", "Maggio", "Giugno",
            "Luglio", "Agosto", "Settembre", "Ottobre", "Novembre", "Dicembre"
        ]

        oggi = datetime.today()
        giorno_nome = giorni_settimana[oggi.weekday()]
        mese_nome = mesi[oggi.month - 1]
        data_formattata = f"{giorno_nome} {oggi.day} {mese_nome} {oggi.year}"
        self.label_data.setText(f"{data_formattata}")

        layout = self.findChild(QGridLayout, "gridLayout_dashboard")

        # Gestione visibilità e posizione in base al ruolo
        if self.role == "dipendente":
            self.bottone_gestione_economia.setVisible(False)
            self.bottone_gestione_dipendenti.setVisible(False)

            # Sposta Logout in colonna centrale sotto "Prodotti"
            layout.removeWidget(self.bottone_logout)
            layout.addWidget(self.bottone_logout, 1, 1)
        elif self.role != "amministratore":
            QMessageBox.critical(self, "Errore", "Ruolo non riconosciuto!")
            self.close()
            return


        self.bottone_ordini.clicked.connect(self.apri_ordini)
        self.bottone_prodotti.clicked.connect(self.apri_prodotti)
        self.bottone_ingredienti.clicked.connect(self.apri_ingredienti)
        self.bottone_gestione_economia.clicked.connect(self.apri_gestione_economia)
        self.bottone_gestione_dipendenti.clicked.connect(self.apri_gestione_dipendenti)
        self.bottone_logout.clicked.connect(self.logout)

    def apri_ordini(self):
        from Viste.vista_ordini import VistaOrdini
        self.vista_ordini = VistaOrdini()
        self.vista_ordini.show()

    def apri_prodotti(self):
        from Viste.vista_prodotti import VistaProdotti
        self.vista_prodotti = VistaProdotti()
        self.vista_prodotti.show()

    def apri_ingredienti(self):
        from Viste.vista_ingredienti import VistaIngredienti
        self.vista_ingredienti = VistaIngredienti()
        self.vista_ingredienti.show()

    def apri_gestione_dipendenti(self):
        from Viste.vista_dipendenti import VistaDipendenti
        self.vista_dipendenti = VistaDipendenti()
        self.vista_dipendenti.show()

    def apri_gestione_economia(self):
        from Viste.vista_scelta_economia     import VistaSceltaEconomia
        from Viste.vista_costi_fissi          import VistaCostiFissi
        from Viste.vista_economia_bp          import VistaTutteBustePaga
        from Viste.vista_economia_ordini      import VistaOrdiniPagati
        from Viste.vista_bilancio             import VistaBilancio
        from Viste.vista_statistiche          import VistaStatisticheProdotti
        # dialog sempre parent=self (VistaHome)
        dialog = VistaSceltaEconomia(self)
        result = dialog.exec()

        if result == 1:

            self.vista_costi = VistaCostiFissi(self)
            self.vista_costi.show()

        elif result == 2:
            self.vista_buste = VistaTutteBustePaga(self)
            self.vista_buste.show()

        elif result == 3:
            self.vista_ordini = VistaOrdiniPagati(self)
            self.vista_ordini.show()

        elif result == 4:
            self.vista_bilancio = VistaBilancio(self)
            self.vista_bilancio.show()

        elif result == 5:
            self.vista_statistiche = VistaStatisticheProdotti(self)
            self.vista_statistiche.show()

    def logout(self):
        risposta = QMessageBox.question(
            self,
            "Conferma Logout",
            "Sei sicuro di voler uscire?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if risposta == QMessageBox.StandardButton.Yes:
            print("Logout confermato")
            from Viste.vista_login import VistaLogin
            self.login_view = VistaLogin()
            self.login_view.show()
            self.close()
        else:
            print("Logout annullato")
