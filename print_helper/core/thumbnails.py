"""Генерация миниатюр для страниц (PDF или PNG)."""
from __future__ import annotations

from io import BytesIO

import fitz  # PyMuPDF
from PIL import Image
from PySide6.QtGui import QImage, QPixmap

from print_helper.core.page import Page, PageSourceType


# Максимальная сторона миниатюры в пикселях.
THUMBNAIL_MAX_SIDE = 160


def render_thumbnail(page: Page, max_side: int = THUMBNAIL_MAX_SIDE) -> QPixmap:
    """
    Отрендерить миниатюру страницы с учётом её поворота.

    Возвращает QPixmap, готовый к отображению в QListWidget.
    """
    if page.source_type is PageSourceType.PDF:
        pil_image = _render_pdf_page(page, max_side)
    else:
        pil_image = _render_png_page(page, max_side)

    if page.rotation:
        # PIL поворачивает против часовой стрелки, нам нужно по часовой.
        pil_image = pil_image.rotate(-page.rotation, expand=True, fillcolor="white")

    return _pil_to_qpixmap(pil_image)


def _render_pdf_page(page: Page, max_side: int) -> Image.Image:
    with fitz.open(page.source_path) as doc:
        pdf_page = doc.load_page(page.page_index)
        rect = pdf_page.rect
        # Подбираем zoom так, чтобы большая сторона была примерно max_side.
        scale = max_side / max(rect.width, rect.height)
        matrix = fitz.Matrix(scale, scale)
        pix = pdf_page.get_pixmap(matrix=matrix, alpha=False)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    return img


def _render_png_page(page: Page, max_side: int) -> Image.Image:
    img = Image.open(page.source_path)
    # Если есть альфа-канал — заливаем белым (для печати это корректно).
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        background = Image.new("RGB", img.size, "white")
        img_rgba = img.convert("RGBA")
        background.paste(img_rgba, mask=img_rgba.split()[-1])
        img = background
    else:
        img = img.convert("RGB")

    img.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
    return img


def _pil_to_qpixmap(img: Image.Image) -> QPixmap:
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    qimg = QImage.fromData(buffer.getvalue(), "PNG")
    return QPixmap.fromImage(qimg)