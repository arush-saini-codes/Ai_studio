from schemas.scene_schema import ScenePlan, Scene
from app.logging_config import setup_logging
import hashlib

logger = setup_logging()

class AssetPipeline:
    def __init__(self):
        pass

    def get_cache_key(self, scene: Scene, provider_name: str) -> str:
        data = f"{scene.narration}_{scene.image_prompt}_{provider_name}"
        return hashlib.md5(data.encode('utf-8')).hexdigest()

    def process_scene_decision(self, scene: Scene) -> str:
        """
        Scene Decision Engine:
        Priority:
        1. avatar only for hook/reaction/twist/payoff;
        2. stock assets first for realism;
        3. AI image/video only when stock does not match;
        4. text card only for dramatic emphasis.
        """
        if scene.section in ["hook", "reaction", "twist", "payoff"]:
            return "avatar"
        
        # In a real implementation, we would query the stock API here
        # to see if a match exists. For the engine logic:
        stock_match_found = True # Placeholder
        if stock_match_found:
            return "stock_video" # Or stock_image
            
        ai_match_needed = True # Placeholder
        if ai_match_needed:
            return "ai_image" # Or ai_video
            
        return "text_card"

    def run(self, plan: ScenePlan):
        logger.info("Running Asset Pipeline with Scene Decision Engine...")
        for scene in plan.scenes:
            visual_choice = self.process_scene_decision(scene)
            scene.visual_type = visual_choice
            logger.info(f"Scene {scene.scene_id} ({scene.section}) assigned visual type: {visual_choice}")
            
            # TODO: Call actual providers to generate/fetch assets based on visual_choice
            # Check cache using self.get_cache_key(scene, "provider_name") before generating
            
        return plan
