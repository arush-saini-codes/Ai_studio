from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass
class StoryContext:
    topic: str
    category: str = "general"
    target_duration: int = 60

@dataclass
class Story:
    title: str
    hook: str
    setup: str
    build: str
    reveal: str
    payoff: str
    cta: str
    emotion_arc: List[str] = field(default_factory=list)
    duration_estimate: int = 60
    
    def to_dict(self):
        return {
            "title": self.title,
            "hook": self.hook,
            "setup": self.setup,
            "build": self.build,
            "reveal": self.reveal,
            "payoff": self.payoff,
            "cta": self.cta,
            "emotion_arc": self.emotion_arc,
            "duration_estimate": self.duration_estimate
        }
