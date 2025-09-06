import os
from PyQt6.QtWidgets import QDialog, QMainWindow
from PyQt6 import uic

class VistaSceltaEconomia(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        ui_path = os.path.join(os.path.dirname(__file__), "vista_scelta_economia.ui")
        uic.loadUi(ui_path, self)

        self.btnCosti.clicked.connect(lambda: self.done(1))
        self.btnBuste.clicked.connect(lambda: self.done(2))
        self.btnOrdini.clicked.connect(lambda: self.done(3))
        self.btnBilancio.clicked.connect(lambda: self.done(4))
        self.btnStatistiche.clicked.connect(lambda: self.done(5))

    def exec(self) -> int:
        self.adjustSize()

        parent = self.parent()
        while parent is not None and not isinstance(parent, QMainWindow):
            parent = parent.parent()

        if isinstance(parent, QMainWindow):
            pg = parent.geometry()
            new_x = pg.x() + (pg.width() - self.width()) // 2
            new_y = pg.y() + (pg.height() - self.height()) // 2
            self.move(new_x, new_y)

        return super().exec()
