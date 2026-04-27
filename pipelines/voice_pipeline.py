from schemas.scene_schema import ScenePlan
from app.logging_config import setup_logging

logger = setup_logging()

class VoicePipeline:
    def __init__(self):
        pass

    def run(self, plan: ScenePlan) -> ScenePlan:
        logger.info("Generating voice for scenes...")
        return plan
