from abc import ABC, abstractmethod
from typing import List, Dict

class BaseTranscriptionProvider(ABC):
    @abstractmethod
    def transcribe(self, audio_path: str, **kwargs) -> List[Dict]:
        pass
