import os
import subprocess
from schemas.scene_schema import ScenePlan
from app.logging_config import setup_logging
from app.config import Config

logger = setup_logging()

class VoicePipeline:
    def __init__(self):
        pass

    def run(self, plan: ScenePlan, quality) -> ScenePlan:
        logger.info("Generating voice for scenes using Edge-TTS...")
        audio_dir = os.path.join(Config.OUTPUT_DIR, "drafts", "audio")
        os.makedirs(audio_dir, exist_ok=True)
        
        for scene in plan.scenes:
            output_file = os.path.join(audio_dir, f"scene_{scene.scene_id}.mp3")
            try:
                # Use edge-tts command line via python -m
                # Default voice: en-US-GuyNeural
                cmd = [
                    "python", "-m", "edge_tts",
                    "--text", scene.text,
                    "--write-media", output_file,
                    "--voice", "en-US-GuyNeural"
                ]
                subprocess.run(cmd, check=True, capture_output=True)
                scene.audio_path = output_file
                quality.log_file(output_file)
                quality.log_provider("edge-tts")
            except Exception as e:
                logger.error(f"Edge-TTS failed for scene {scene.scene_id}: {e}")
                quality.log_failure(f"voice_scene_{scene.scene_id}", str(e))
                
        return plan
