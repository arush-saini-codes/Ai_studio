from app.logging_config import setup_logging
from pipelines.quality_pipeline import QualityPipeline
from pipelines.story_pipeline import StoryPipeline
from pipelines.director_pipeline import DirectorPipeline
from pipelines.voice_pipeline import VoicePipeline
from pipelines.asset_pipeline import AssetPipeline
from pipelines.caption_pipeline import CaptionPipeline
from pipelines.video_pipeline import VideoPipeline
from schemas.story_schema import StoryContext
from schemas.render_schema import RenderConfig
from app.config import Config
import os
import json

logger = setup_logging()

def ensure_dirs():
    dirs = [
        Config.OUTPUT_DIR,
        os.path.join(Config.OUTPUT_DIR, "drafts"),
        os.path.join(Config.OUTPUT_DIR, "drafts", "audio"),
        os.path.join(Config.OUTPUT_DIR, "drafts", "visuals"),
        os.path.join(Config.OUTPUT_DIR, "reports")
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)

def run_pipeline(topic: str):
    logger.info("Initializing Orchestrator...")
    ensure_dirs()
    quality = QualityPipeline(topic)
    
    try:
        # Step 1: Story Pipeline
        logger.info(f"Generating story for topic: {topic}")
        story_context = StoryContext(topic=topic)
        story_pipeline = StoryPipeline()
        story = story_pipeline.run(story_context)
        
        story_path = os.path.join(Config.OUTPUT_DIR, "drafts", "story.json")
        with open(story_path, "w", encoding="utf-8") as f:
            json.dump(story.to_dict(), f, indent=2)
        quality.log_file(story_path)
        
        # Step 2: Director Pipeline
        logger.info("Planning scenes...")
        director_pipeline = DirectorPipeline()
        scene_plan = director_pipeline.run(story)
        
        plan_path = os.path.join(Config.OUTPUT_DIR, "drafts", "scene_plan.json")
        with open(plan_path, "w", encoding="utf-8") as f:
            json.dump(scene_plan.to_dict(), f, indent=2)
        quality.log_file(plan_path)
        
        # Step 3: Voice Pipeline
        logger.info("Generating voice...")
        voice_pipeline = VoicePipeline()
        scene_plan = voice_pipeline.run(scene_plan, quality)
        
        # Step 4: Asset Pipeline
        logger.info("Generating assets...")
        asset_pipeline = AssetPipeline()
        scene_plan = asset_pipeline.run(scene_plan, quality)
        
        # Step 5: Caption Pipeline
        logger.info("Generating captions...")
        caption_pipeline = CaptionPipeline()
        scene_plan = caption_pipeline.run(scene_plan, quality)
        
        # Step 6: Video Pipeline
        logger.info("Composing final video...")
        render_config = RenderConfig(resolution=(1080, 1920))
        video_pipeline = VideoPipeline()
        final_video_path = video_pipeline.run(scene_plan, render_config)
        
        quality.set_final_output(final_video_path)
        logger.info("Pipeline completed successfully!")
    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        quality.log_failure("orchestration", str(e))
    finally:
        quality.save_report()
