from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Scene:
    scene_id: int
    section: str
    visual_type: str # avatar, stock_video, stock_image, ai_image, ai_video, text_card
    narration: str
    image_prompt: Optional[str] = None
    negative_prompt: Optional[str] = None
    camera: str = "static"
    emotion: str = "neutral"
    duration: float = 2.0
    
    # Rendered asset paths
    audio_path: Optional[str] = None
    visual_path: Optional[str] = None
    
    def to_dict(self):
        return {
            "scene_id": self.scene_id,
            "section": self.section,
            "visual_type": self.visual_type,
            "narration": self.narration,
            "image_prompt": self.image_prompt,
            "negative_prompt": self.negative_prompt,
            "camera": self.camera,
            "emotion": self.emotion,
            "duration": self.duration,
            "audio_path": self.audio_path,
            "visual_path": self.visual_path
        }

@dataclass
class ScenePlan:
    title: str
    total_scenes: int
    total_duration: float
    scenes: List[Scene] = field(default_factory=list)
    
    def to_dict(self):
        return {
            "title": self.title,
            "total_scenes": self.total_scenes,
            "total_duration": self.total_duration,
            "scenes": [s.to_dict() for s in self.scenes]
        }
