from abc import ABC, abstractmethod
from typing import Any


class ReportBase(ABC):
    @abstractmethod
    def generate(self, data: list[dict[str, Any]]) -> list[dict[str, Any]]:
        pass

    @abstractmethod
    def get_headers(self) -> list[str]:
        pass
