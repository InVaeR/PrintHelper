"""Загрузка файлов и формирование списка страниц."""
from __future__ import annotations

from pathlib import Path

import fitz  # PyMuPDF

from print_helper.core.page import Page, PageSourceType


SUPPORTED_EXTENSIONS = {".pdf", ".png"}


def load_files(paths: list[Path]) -> list[Page]:
    """
    Загрузить список файлов и вернуть плоский список страниц.

    Неподдерживаемые расширения пропускаются.
    """
    pages: list[Page] = []
    for path in paths:
        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue
        pages.extend(load_file(path))
    return pages


def load_file(path: Path) -> list[Page]:
    """Загрузить один файл и вернуть список страниц."""
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return _load_pdf(path)
    if suffix == ".png":
        return [_load_png(path)]
    raise ValueError(f"Неподдерживаемый формат файла: {suffix}")


def _load_pdf(path: Path) -> list[Page]:
    pages: list[Page] = []
    with fitz.open(path) as doc:
        for i in range(doc.page_count):
            pages.append(
                Page(
                    source_path=path,
                    source_type=PageSourceType.PDF,
                    page_index=i,
                )
            )
    return pages


def _load_png(path: Path) -> Page:
    return Page(
        source_path=path,
        source_type=PageSourceType.PNG,
        page_index=0,
    )