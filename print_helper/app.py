"""Запуск приложения."""
from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication

from print_helper.gui.main_window import MainWindow


def run() -> int:
    """Запустить приложение. Возвращает код выхода."""
    app = QApplication(sys.argv)
    app.setApplicationName("PrintHelper")
    app.setOrganizationName("PrintHelper")

    window = MainWindow()
    window.show()

    return app.exec()