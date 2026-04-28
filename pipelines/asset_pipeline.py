import os
from PIL import Image, ImageDraw, ImageFont
from schemas.scene_schema import ScenePlan, Scene
from app.logging_config import setup_logging
from app.config import Config

logger = setup_logging()

class AssetPipeline:
    def __init__(self):
        pass

    def run(self, plan: ScenePlan, quality) -> ScenePlan:
        logger.info("Generating text-card visuals using PIL...")
        visuals_dir = os.path.join(Config.OUTPUT_DIR, "drafts", "visuals")
        os.makedirs(visuals_dir, exist_ok=True)
        
        for scene in plan.scenes:
            output_file = os.path.join(visuals_dir, f"scene_{scene.scene_id}.png")
            try:
                self._generate_text_card(scene, output_file)
                scene.visual_path = output_file
                quality.log_file(output_file)
                quality.log_provider("pillow")
            except Exception as e:
                logger.error(f"Text-card generation failed for scene {scene.scene_id}: {e}")
                quality.log_failure(f"visual_scene_{scene.scene_id}", str(e))
                
        return plan

    def _generate_text_card(self, scene: Scene, output_path: str):
        # 1080x1920 vertical format
        width, height = 1080, 1920
        background_color = (20, 20, 30) # Dark cinematic blue-black
        
        img = Image.new('RGB', (width, height), color=background_color)
        draw = ImageDraw.Draw(img)
        
        # Draw section title at top
        try:
            # Try to use a default system font
            font_title = ImageFont.truetype("arial.ttf", 60)
            font_text = ImageFont.truetype("arial.ttf", 80)
        except:
            font_title = ImageFont.load_default()
            font_text = ImageFont.load_default()
            
        # Title
        title_text = scene.section.upper()
        draw.text((width/2, 200), title_text, fill=(200, 200, 255), font=font_title, anchor="mm")
        
        # Main text wrapping
        words = scene.text.split()
        lines = []
        current_line = []
        for word in words:
            current_line.append(word)
            # Simple wrapping logic
            if len(" ".join(current_line)) > 20:
                lines.append(" ".join(current_line))
                current_line = []
        if current_line:
            lines.append(" ".join(current_line))
            
        y_text = height / 2 - (len(lines) * 45)
        for line in lines:
            draw.text((width/2, y_text), line, fill=(255, 255, 255), font=font_text, anchor="mm")
            y_text += 100
            
        img.save(output_path)
