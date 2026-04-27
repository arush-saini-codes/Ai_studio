from abc import ABC, abstractmethod

class BaseTTSProvider(ABC):
    @abstractmethod
    def generate_audio(self, text: str, output_path: str, **kwargs) -> str:
        pass
