from dataclasses import dataclass

@dataclass
class RenderConfig:
    resolution: tuple
    fps: int = 30
    use_captions: bool = True
    add_bg_music: bool = True
