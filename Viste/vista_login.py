from PyQt6.QtWidgets import QWidget, QMessageBox
from PyQt6 import uic

class VistaLogin(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        uic.loadUi('Viste/vista_login.ui', self)


        self.bottone_login.clicked.connect(self.autentica)

        self.lineEdit_username.returnPressed.connect(self.autentica)
        self.lineEdit_password.returnPressed.connect(self.autentica)

    def autentica(self):

        username = self.lineEdit_username.text().strip()
        password = self.lineEdit_password.text().strip()


        if username == "admin" and password == "adminpass":
            ruolo = "amministratore"
        elif username == "dip" and password == "dip":
            ruolo = "dipendente"
        else:
            QMessageBox.warning(self, "Errore", "Credenziali errate!")
            return


        from Viste.vista_home import VistaHome
        self.home = VistaHome(ruolo)
        self.home.show()
        self.close()
