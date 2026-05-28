"""Унифицированное представление страницы (из PDF или PNG)."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class PageSourceType(str, Enum):
    PDF = "pdf"
    PNG = "png"


class PngScaleMode(str, Enum):
    """Режим масштабирования PNG в целевую страницу A5."""
    FIT = "fit"                # вписать целиком, добавить белые поля
    FIT_WIDTH = "fit_width"    # по ширине, обрезать верх/низ
    FIT_HEIGHT = "fit_height"  # по высоте, обрезать бока


@dataclass
class Page:
    """
    Описание одной исходной страницы.

    Не хранит содержимое в памяти — только ссылку на файл и индекс страницы
    (для многостраничных PDF). Рендеринг и преобразование выполняются при экспорте.
    """
    source_path: Path
    source_type: PageSourceType
    page_index: int = 0          # для PDF — индекс страницы; для PNG всегда 0
    rotation: int = 0            # 0, 90, 180, 270 — поворот, заданный пользователем
    png_scale_mode: PngScaleMode = PngScaleMode.FIT

    def display_name(self) -> str:
        """Имя для отображения в списке."""
        if self.source_type is PageSourceType.PDF:
            return f"{self.source_path.name} [стр. {self.page_index + 1}]"
        return self.source_path.name