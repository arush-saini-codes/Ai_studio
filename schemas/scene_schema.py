from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Scene:
    scene_id: int
    section: str
    text: str
    duration: float
    emotion: str
    visual_type: str = "text_card"
    asset_query: str = ""
    generation_prompt: str = ""
    camera_effect: str = "static"
    caption_style: str = "default"
    
    # Rendered asset paths
    audio_path: Optional[str] = None
    visual_path: Optional[str] = None
    
    def to_dict(self):
        return {
            "scene_id": self.scene_id,
            "section": self.section,
            "text": self.text,
            "duration": self.duration,
            "emotion": self.emotion,
            "visual_type": self.visual_type,
            "asset_query": self.asset_query,
            "generation_prompt": self.generation_prompt,
            "camera_effect": self.camera_effect,
            "caption_style": self.caption_style,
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
