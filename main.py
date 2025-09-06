import sys, os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QPalette, QColor
from Viste.vista_login import VistaLogin

def make_dark_palette():
    p = QPalette()
    p.setColor(QPalette.ColorRole.Window, QColor(30, 30, 30))
    p.setColor(QPalette.ColorRole.WindowText, QColor(220, 220, 220))
    p.setColor(QPalette.ColorRole.Base, QColor(45, 45, 45))
    p.setColor(QPalette.ColorRole.AlternateBase, QColor(60, 60, 60))
    p.setColor(QPalette.ColorRole.Text, QColor(230, 230, 230))
    p.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
    p.setColor(QPalette.ColorRole.ButtonText, QColor(230, 230, 230))
    p.setColor(QPalette.ColorRole.Highlight, QColor(70, 70, 70))
    p.setColor(QPalette.ColorRole.HighlightedText, QColor(20, 20, 20))
    return p

def main():
    app = QApplication(sys.argv)

    app.setStyle("Fusion")
    app.setPalette(make_dark_palette())

    login = VistaLogin()
    login.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
