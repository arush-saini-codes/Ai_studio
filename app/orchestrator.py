from app.logging_config import setup_logging
from pipelines.quality_pipeline import QualityPipeline

logger = setup_logging()

def run_pipeline(topic: str):
    logger.info("Initializing Orchestrator...")
    quality = QualityPipeline()
    
    try:
        # Step 1: Story Pipeline
        logger.info(f"Generating story for topic: {topic}")
        # TODO: call story_pipeline
        
        # Step 2: Director Pipeline
        logger.info("Planning scenes...")
        # TODO: call director_pipeline
        
        # Step 3: Asset Pipeline (Decision Engine + Voice/Avatar/Image generation)
        logger.info("Generating assets...")
        # TODO: call asset_pipeline
        
        # Step 4: Video Pipeline (Composition)
        logger.info("Composing final video...")
        # TODO: call video_pipeline
        
        quality.set_final_output("output/final/video.mp4")
        logger.info("Pipeline completed successfully!")
    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        quality.log_failure("orchestration", str(e))
    finally:
        quality.save_report()
