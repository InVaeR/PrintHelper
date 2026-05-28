"""Главное окно приложения."""
from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QSplitter,
    QVBoxLayout,
    QWidget,
)

from print_helper.core.loaders import SUPPORTED_EXTENSIONS, load_files
from print_helper.gui.pages_list import PagesListWidget


class MainWindow(QMainWindow):
    """Главное окно PrintHelper."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PrintHelper")
        self.resize(1200, 800)
        self.setAcceptDrops(True)

        self._build_ui()
        self._build_menu()
        self._update_status()

    # --- построение UI ---------------------------------------------------

    def _build_ui(self) -> None:
        central = QWidget(self)
        self.setCentralWidget(central)

        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)

        splitter = QSplitter(Qt.Orientation.Horizontal, self)
        root_layout.addWidget(splitter)

        # Левая панель — список страниц.
        self.pages_list = PagesListWidget(splitter)
        self.pages_list.pages_changed.connect(self._update_status)
        splitter.addWidget(self.pages_list)

        # Центральная панель — заглушка.
        center = QWidget(splitter)
        center_layout = QVBoxLayout(center)
        center_layout.addWidget(QLabel("Превью страницы", center))
        splitter.addWidget(center)

        # Правая панель — заглушка.
        right = QWidget(splitter)
        right_layout = QVBoxLayout(right)
        right_layout.addWidget(QLabel("Настройки", right))
        splitter.addWidget(right)

        splitter.setStretchFactor(0, 4)
        splitter.setStretchFactor(1, 4)
        splitter.setStretchFactor(2, 3)

    def _build_menu(self) -> None:
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("&Файл")

        open_action = QAction("&Открыть файлы…", self)
        open_action.setShortcut(QKeySequence.StandardKey.Open)
        open_action.triggered.connect(self._on_open_files)
        file_menu.addAction(open_action)

        clear_action = QAction("Очистить список", self)
        clear_action.triggered.connect(self._on_clear)
        file_menu.addAction(clear_action)

        file_menu.addSeparator()

        exit_action = QAction("Выход", self)
        exit_action.setShortcut(QKeySequence.StandardKey.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

    # --- действия пользователя ------------------------------------------

    def _on_open_files(self) -> None:
        filter_str = "Поддерживаемые файлы (*.pdf *.png);;PDF (*.pdf);;PNG (*.png)"
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Выберите PDF или PNG файлы",
            "",
            filter_str,
        )
        if not files:
            return
        self._load_paths([Path(f) for f in files])

    def _on_clear(self) -> None:
        if self.pages_list.count() == 0:
            return
        reply = QMessageBox.question(
            self,
            "Очистить список",
            "Удалить все загруженные страницы?",
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.pages_list.clear_pages()

    def _load_paths(self, paths: list[Path]) -> None:
        try:
            pages = load_files(paths)
        except Exception as e:  # noqa: BLE001
            QMessageBox.critical(self, "Ошибка загрузки", str(e))
            return

        if not pages:
            QMessageBox.information(
                self,
                "Нет страниц",
                "Не удалось загрузить ни одной страницы из выбранных файлов.",
            )
            return

        self.pages_list.add_pages(pages)

    # --- статусбар -------------------------------------------------------

    def _update_status(self) -> None:
        count = self.pages_list.count()
        if count == 0:
            self.statusBar().showMessage("Готово. Откройте файлы или перетащите их в окно.")
        else:
            self.statusBar().showMessage(f"Загружено страниц: {count}")

    # --- drag-and-drop файлов в окно ------------------------------------

    def dragEnterEvent(self, event) -> None:
        if event.mimeData().hasUrls() and self._has_supported_urls(event.mimeData().urls()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragMoveEvent(self, event) -> None:
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event) -> None:
        urls = event.mimeData().urls()
        paths = [Path(u.toLocalFile()) for u in urls if u.isLocalFile()]
        paths = [p for p in paths if p.suffix.lower() in SUPPORTED_EXTENSIONS]
        if paths:
            self._load_paths(paths)
            event.acceptProposedAction()
        else:
            event.ignore()

    @staticmethod
    def _has_supported_urls(urls) -> bool:
        for url in urls:
            if not url.isLocalFile():
                continue
            if Path(url.toLocalFile()).suffix.lower() in SUPPORTED_EXTENSIONS:
                return True
        return False