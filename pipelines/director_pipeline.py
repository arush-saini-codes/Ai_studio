from schemas.story_schema import Story
from schemas.scene_schema import ScenePlan, Scene
from app.logging_config import setup_logging

logger = setup_logging()

class DirectorPipeline:
    def __init__(self):
        pass

    def run(self, story: Story) -> ScenePlan:
        logger.info(f"Planning scenes for story: {story.title}")
        
        scenes = [
            Scene(scene_id=1, section="hook", text=story.hook, duration=5.0, emotion="curious"),
            Scene(scene_id=2, section="setup", text=story.setup, duration=8.0, emotion="neutral"),
            Scene(scene_id=3, section="build", text=story.build, duration=10.0, emotion="suspense"),
            Scene(scene_id=4, section="reveal", text=story.reveal, duration=8.0, emotion="shock"),
            Scene(scene_id=5, section="payoff", text=story.payoff, duration=7.0, emotion="relief"),
            Scene(scene_id=6, section="cta", text=story.cta, duration=5.0, emotion="happy")
        ]
        
        total_duration = sum(s.duration for s in scenes)
        
        return ScenePlan(
            title=story.title,
            total_scenes=len(scenes),
            total_duration=total_duration,
            scenes=scenes
        )
