import os
import json
from schemas.scene_schema import ScenePlan
from app.logging_config import setup_logging
from app.config import Config

logger = setup_logging()

class CaptionPipeline:
    def __init__(self):
        pass

    def run(self, plan: ScenePlan, quality) -> ScenePlan:
        logger.info("Generating captions for scenes...")
        
        captions = []
        current_time = 0.0
        
        srt_content = ""
        
        for i, scene in enumerate(plan.scenes):
            start_time = current_time
            end_time = current_time + scene.duration
            
            captions.append({
                "index": i + 1,
                "text": scene.text,
                "start": start_time,
                "end": end_time
            })
            
            # Format as SRT
            srt_content += f"{i+1}\n"
            srt_content += f"{self._format_time(start_time)} --> {self._format_time(end_time)}\n"
            srt_content += f"{scene.text}\n\n"
            
            current_time = end_time
            
        # Save JSON
        json_path = os.path.join(Config.OUTPUT_DIR, "drafts", "captions.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(captions, f, indent=2)
        quality.log_file(json_path)
            
        # Save SRT
        srt_path = os.path.join(Config.OUTPUT_DIR, "drafts", "captions.srt")
        with open(srt_path, "w", encoding="utf-8") as f:
            f.write(srt_content)
        quality.log_file(srt_path)
            
        return plan

    def _format_time(self, seconds: float) -> str:
        hrs = int(seconds // 3600)
        mins = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        msecs = int((seconds * 1000) % 1000)
        return f"{hrs:02}:{mins:02}:{secs:02},{msecs:03}"
