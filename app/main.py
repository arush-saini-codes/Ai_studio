import argparse
import sys
from app.orchestrator import run_pipeline
from app.logging_config import setup_logging
from app.config import Config

logger = setup_logging()

def main():
    parser = argparse.ArgumentParser(description="AI Storytelling Studio v2")
    parser.add_argument("--dry-run", action="store_true", help="Validate config and providers without generating video")
    parser.add_argument("--topic", type=str, help="Topic for story generation")
    
    args = parser.parse_args()

    if args.dry_run:
        logger.info("Starting DRY RUN...")
        # Validate directories
        dirs = [Config.CACHE_DIR, Config.OUTPUT_DIR, Config.ASSETS_DIR, 
                os.path.join(Config.OUTPUT_DIR, "drafts"), 
                os.path.join(Config.OUTPUT_DIR, "reports"),
                os.path.join(Config.OUTPUT_DIR, "drafts", "audio"),
                os.path.join(Config.OUTPUT_DIR, "drafts", "visuals")]
        for d in dirs:
            if not os.path.exists(d):
                logger.warning(f"Directory {d} does not exist. It will be created during a normal run.")
            else:
                logger.info(f"Directory {d} OK.")
        
        # Check providers
        if os.getenv("GROQ_API_KEY"):
            logger.info("Provider: Groq API Key found.")
        else:
            logger.warning("Provider: Groq API Key missing. Will use fallback.")
        
        logger.info(f"Loaded config: COST_MODE={Config.COST_MODE}, QUALITY_MODE={Config.QUALITY_MODE}")
        logger.info("DRY RUN completed successfully.")
        sys.exit(0)
    
    if args.topic:
        logger.info(f"Starting full pipeline for topic: {args.topic}")
        run_pipeline(topic=args.topic)
    else:
        logger.error("Please provide a topic using --topic or use --dry-run")
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    import os
    main()
