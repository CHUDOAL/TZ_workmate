from abc import ABC, abstractmethod
from typing import List, Dict

class Abst_Report(ABC):
    @abstractmethod
    def generate(self, files: List[str]) -> List[Dict]:
        pass