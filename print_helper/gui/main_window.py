"""Главное окно приложения."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QSplitter,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    """Главное окно PrintHelper."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PrintHelper")
        self.resize(1200, 800)

        self._build_ui()

    def _build_ui(self) -> None:
        central = QWidget(self)
        self.setCentralWidget(central)

        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)

        splitter = QSplitter(Qt.Orientation.Horizontal, self)
        root_layout.addWidget(splitter)

        # Левая панель — список страниц (заглушка).
        left = QWidget(splitter)
        left_layout = QVBoxLayout(left)
        left_layout.addWidget(QLabel("Список страниц", left))
        splitter.addWidget(left)

        # Центральная панель — превью миниатюры/информация (заглушка).
        center = QWidget(splitter)
        center_layout = QVBoxLayout(center)
        center_layout.addWidget(QLabel("Превью страницы", center))
        splitter.addWidget(center)

        # Правая панель — настройки (заглушка).
        right = QWidget(splitter)
        right_layout = QVBoxLayout(right)
        right_layout.addWidget(QLabel("Настройки", right))
        splitter.addWidget(right)

        splitter.setStretchFactor(0, 2)
        splitter.setStretchFactor(1, 5)
        splitter.setStretchFactor(2, 3)

        self.statusBar().showMessage("Готово")