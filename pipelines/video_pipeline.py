import os
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips
from schemas.scene_schema import ScenePlan
from schemas.render_schema import RenderConfig
from app.logging_config import setup_logging
from app.config import Config
from datetime import datetime

logger = setup_logging()

class VideoPipeline:
    def __init__(self):
        pass

    def run(self, plan: ScenePlan, config: RenderConfig) -> str:
        logger.info("Composing final video using MoviePy...")
        
        clips = []
        for scene in plan.scenes:
            if not scene.visual_path or not scene.audio_path:
                logger.warning(f"Skipping scene {scene.scene_id} due to missing assets.")
                continue
                
            audio = AudioFileClip(scene.audio_path)
            # Use audio duration for the visual clip
            visual = ImageClip(scene.visual_path).set_duration(audio.duration)
            clip = visual.set_audio(audio)
            clips.append(clip)
            
        if not clips:
            raise Exception("No valid clips to compose.")
            
        final_video = concatenate_videoclips(clips, method="compose")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"final_draft_{timestamp}.mp4"
        output_path = os.path.join(Config.OUTPUT_DIR, "drafts", output_filename)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        final_video.write_videofile(output_path, fps=config.fps, codec="libx264", audio_codec="aac")
        
        return output_path
