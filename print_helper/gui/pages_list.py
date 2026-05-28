"""Левая панель: список загруженных страниц с миниатюрами."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (
    QAbstractItemView,
    QListWidget,
    QListWidgetItem,
    QMenu,
)

from print_helper.core.page import Page
from print_helper.core.thumbnails import THUMBNAIL_MAX_SIDE, render_thumbnail


# Роль для хранения объекта Page в элементе списка.
PAGE_ROLE = Qt.ItemDataRole.UserRole + 1


class PagesListWidget(QListWidget):
    """
    Список страниц с миниатюрами.

    Поддерживает:
    - drag-and-drop переупорядочивание;
    - удаление выделенных страниц (Delete);
    - поворот по/против часовой стрелки через контекстное меню;
    - сигнал об изменении списка.
    """

    pages_changed = Signal()

    def __init__(self, parent=None) -> None:
        super().__init__(parent)

        self.setViewMode(QListWidget.ViewMode.IconMode)
        self.setIconSize(QSize(THUMBNAIL_MAX_SIDE, THUMBNAIL_MAX_SIDE))
        self.setResizeMode(QListWidget.ResizeMode.Adjust)
        self.setMovement(QListWidget.Movement.Snap)
        self.setSpacing(8)
        self.setUniformItemSizes(False)
        self.setWordWrap(True)
        self.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
        self.setDragDropMode(QAbstractItemView.DragDropMode.InternalMove)
        self.setDefaultDropAction(Qt.DropAction.MoveAction)

        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self._show_context_menu)

        self.model().rowsMoved.connect(lambda *_: self.pages_changed.emit())

    # --- публичный API ---------------------------------------------------

    def add_pages(self, pages: list[Page]) -> None:
        """Добавить страницы в конец списка."""
        for page in pages:
            self._append_page_item(page)
        if pages:
            self.pages_changed.emit()

    def get_pages(self) -> list[Page]:
        """Получить список страниц в текущем порядке."""
        result: list[Page] = []
        for i in range(self.count()):
            item = self.item(i)
            page: Page = item.data(PAGE_ROLE)
            result.append(page)
        return result

    def clear_pages(self) -> None:
        """Очистить список."""
        if self.count() == 0:
            return
        self.clear()
        self.pages_changed.emit()

    # --- внутренние методы ----------------------------------------------

    def _append_page_item(self, page: Page) -> None:
        item = QListWidgetItem()
        item.setText(page.display_name())
        item.setData(PAGE_ROLE, page)
        item.setIcon(render_thumbnail(page))
        item.setSizeHint(QSize(THUMBNAIL_MAX_SIDE + 20, THUMBNAIL_MAX_SIDE + 40))
        item.setTextAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignBottom)
        item.setToolTip(str(page.source_path))
        self.addItem(item)

    def _refresh_item(self, item: QListWidgetItem) -> None:
        page: Page = item.data(PAGE_ROLE)
        item.setIcon(render_thumbnail(page))

    def _show_context_menu(self, position) -> None:
        item = self.itemAt(position)
        if item is None:
            return

        menu = QMenu(self)

        rotate_cw = QAction("Повернуть по часовой стрелке", self)
        rotate_cw.triggered.connect(lambda: self._rotate_selected(90))
        menu.addAction(rotate_cw)

        rotate_ccw = QAction("Повернуть против часовой стрелки", self)
        rotate_ccw.triggered.connect(lambda: self._rotate_selected(-90))
        menu.addAction(rotate_ccw)

        rotate_180 = QAction("Повернуть на 180°", self)
        rotate_180.triggered.connect(lambda: self._rotate_selected(180))
        menu.addAction(rotate_180)

        menu.addSeparator()

        delete_action = QAction("Удалить", self)
        delete_action.setShortcut(QKeySequence(Qt.Key.Key_Delete))
        delete_action.triggered.connect(self._delete_selected)
        menu.addAction(delete_action)

        menu.exec(self.mapToGlobal(position))

    def _rotate_selected(self, delta_degrees: int) -> None:
        items = self.selectedItems()
        if not items:
            return
        for item in items:
            page: Page = item.data(PAGE_ROLE)
            page.rotation = (page.rotation + delta_degrees) % 360
            self._refresh_item(item)
        self.pages_changed.emit()

    def _delete_selected(self) -> None:
        items = self.selectedItems()
        if not items:
            return
        for item in items:
            row = self.row(item)
            self.takeItem(row)
        self.pages_changed.emit()

    # --- обработка клавиш ------------------------------------------------

    def keyPressEvent(self, event) -> None:
        if event.key() in (Qt.Key.Key_Delete, Qt.Key.Key_Backspace):
            self._delete_selected()
            return
        super().keyPressEvent(event)