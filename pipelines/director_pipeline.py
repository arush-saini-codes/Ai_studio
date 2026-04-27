from schemas.story_schema import Story
from schemas.scene_schema import ScenePlan, Scene
from app.logging_config import setup_logging

logger = setup_logging()

class DirectorPipeline:
    def __init__(self):
        pass

    def run(self, story: Story) -> ScenePlan:
        logger.info(f"Planning scenes for story: {story.title}")
        # Break story into scenes
        plan = ScenePlan(
            title=story.title,
            total_scenes=1,
            total_duration=10.0,
            scenes=[
                Scene(scene_id=1, section="hook", visual_type="avatar", narration=story.hook)
            ]
        )
        return plan
