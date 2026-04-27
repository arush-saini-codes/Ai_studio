from abc import ABC, abstractmethod

class BaseVideoProvider(ABC):
    @abstractmethod
    def generate_video(self, prompt: str, output_path: str, **kwargs) -> str:
        pass
