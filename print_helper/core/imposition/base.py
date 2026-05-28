"""Базовый класс для раскладок."""
from __future__ import annotations

from abc import ABC, abstractmethod

from print_helper.core.page import Page


class ImpositionBase(ABC):
    """Базовый класс алгоритма раскладки."""

    @abstractmethod
    def build(self, pages: list[Page]) -> None:
        """Построить раскладку. Будет реализовано на следующих этапах."""
        raise NotImplementedError