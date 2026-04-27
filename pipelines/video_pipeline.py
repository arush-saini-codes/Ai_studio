from schemas.scene_schema import ScenePlan
from schemas.render_schema import RenderConfig
from app.logging_config import setup_logging

logger = setup_logging()

class VideoPipeline:
    def __init__(self):
        pass

    def run(self, plan: ScenePlan, config: RenderConfig) -> str:
        logger.info("Composing final video...")
        return "output/final/video.mp4"
