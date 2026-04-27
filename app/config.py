import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    COST_MODE = os.getenv("COST_MODE", "zero")
    QUALITY_MODE = os.getenv("QUALITY_MODE", "max")
    ALLOW_PAID_APIS = os.getenv("ALLOW_PAID_APIS", "false").lower() == "true"
    ALLOW_FREE_CLOUD_LLM = os.getenv("ALLOW_FREE_CLOUD_LLM", "true").lower() == "true"
    ALLOW_FACE_UPLOAD = os.getenv("ALLOW_FACE_UPLOAD", "false").lower() == "true"
    ALLOW_STOCK_API = os.getenv("ALLOW_STOCK_API", "true").lower() == "true"
    ALLOW_RANDOM_WEB_SCRAPING = os.getenv("ALLOW_RANDOM_WEB_SCRAPING", "false").lower() == "true"
    
    DEFAULT_LANGUAGE = os.getenv("DEFAULT_LANGUAGE", "en")
    TARGET_RESOLUTION = tuple(map(int, os.getenv("TARGET_RESOLUTION", "2160x3840").split("x")))
    WORKING_RESOLUTION = tuple(map(int, os.getenv("WORKING_RESOLUTION", "1080x1920").split("x")))
    FINAL_UPSCALE = os.getenv("FINAL_UPSCALE", "true").lower() == "true"
    
    LLM_FALLBACK_ORDER = os.getenv("LLM_FALLBACK_ORDER", "ollama,groq,gemini,cloudflare").split(",")
    TTS_PROVIDER = os.getenv("TTS_PROVIDER", "kokoro")
    TTS_FALLBACK = os.getenv("TTS_FALLBACK", "edge_tts")
    AVATAR_PROVIDER = os.getenv("AVATAR_PROVIDER", "musetalk")
    IMAGE_PROVIDER = os.getenv("IMAGE_PROVIDER", "flux_schnell")
    IMAGE_FALLBACK = os.getenv("IMAGE_FALLBACK", "sdxl")
    VIDEO_PROVIDER = os.getenv("VIDEO_PROVIDER", "wan_local_optional")
    STOCK_PROVIDER = os.getenv("STOCK_PROVIDER", "pexels")
    
    # Path settings
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    CACHE_DIR = os.path.join(BASE_DIR, "cache")
    OUTPUT_DIR = os.path.join(BASE_DIR, "output")
    ASSETS_DIR = os.path.join(BASE_DIR, "assets")
