from abc import ABC, abstractmethod

class BaseAvatarProvider(ABC):
    @abstractmethod
    def generate_avatar_video(self, audio_path: str, source_image: str, output_path: str, **kwargs) -> str:
        pass
