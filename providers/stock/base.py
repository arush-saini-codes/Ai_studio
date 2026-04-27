from abc import ABC, abstractmethod
from typing import Optional

class BaseStockProvider(ABC):
    @abstractmethod
    def search_video(self, query: str, output_path: str, **kwargs) -> Optional[str]:
        pass
        
    @abstractmethod
    def search_image(self, query: str, output_path: str, **kwargs) -> Optional[str]:
        pass
