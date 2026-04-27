from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass
class StoryContext:
    topic: str
    category: str
    target_duration: int = 60

@dataclass
class Story:
    title: str
    hook: str
    setup: str
    problem: str
    escalation: str
    twist: str
    payoff: str
    emotion_arc: List[str] = field(default_factory=list)
    duration_estimate: int = 60
    
    def to_dict(self):
        return {
            "title": self.title,
            "hook": self.hook,
            "setup": self.setup,
            "problem": self.problem,
            "escalation": self.escalation,
            "twist": self.twist,
            "payoff": self.payoff,
            "emotion_arc": self.emotion_arc,
            "duration_estimate": self.duration_estimate
        }
