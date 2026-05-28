"""Раскладка: одна страница A5 по центру листа A4."""
from __future__ import annotations

from print_helper.core.imposition.base import ImpositionBase
from print_helper.core.page import Page


class CenteredImposition(ImpositionBase):
    def build(self, pages: list[Page]) -> None:
        raise NotImplementedError("Будет реализовано на шаге 3.")