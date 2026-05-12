from abc import ABC, abstractmethod


class BaseReport(ABC):
    def __init__(self, rows):
        self.rows = rows

    @abstractmethod
    def build(self):
        pass