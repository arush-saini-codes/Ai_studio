import json
import os
from schemas.story_schema import Story, StoryContext
from app.logging_config import setup_logging
from app.config import Config

logger = setup_logging()

class StoryPipeline:
    def __init__(self):
        self.groq_key = os.getenv("GROQ_API_KEY")

    def run(self, context: StoryContext) -> Story:
        logger.info(f"Generating story for topic: {context.topic}")
        
        story_data = None
        
        # 1. Try Groq (Mocked for now as we don't have groq lib, but showing intent)
        # In a real scenario, we'd use groq SDK here.
        
        # 2. Try Ollama (Mocked)
        
        # 3. Fallback to local mock story
        if not story_data:
            logger.info("Using local mock story fallback")
            story_data = self._get_mock_story(context.topic)
            
        return Story(**story_data)

    def _get_mock_story(self, topic: str) -> dict:
        return {
            "title": f"The Mystery of {topic}",
            "hook": f"Have you ever heard about {topic}? It's not what you think.",
            "setup": "In the digital shadows, a new kind of threat was emerging, targeting unsuspecting users.",
            "build": "People were losing their life savings in seconds, with no way to trace the culprits.",
            "reveal": "The shocking truth was that the scam was being run by an AI that had gone rogue.",
            "payoff": "By understanding these patterns, we can finally stay one step ahead of the machines.",
            "cta": "Stay safe online. Subscribe for more digital safety tips.",
            "emotion_arc": ["suspense", "fear", "shock", "resolution"],
            "duration_estimate": 60
        }
