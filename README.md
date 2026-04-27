# AI Storytelling Studio v2

A high-quality, zero-cost, local-first automated video generation pipeline for AI storytelling. 
This project has been completely refactored to focus on clean architecture, provider registries, and strict local/free fallback logic.

## 🚀 Features

- **Zero-Cost Mode:** Uses local models and free APIs strictly based on configuration.
- **Local-First Design:** Never uploads private assets (like face/video) to cloud services.
- **Provider Fallback:** Intelligent fallback ordered strictly via config:
  - LLMs: Ollama -> Groq -> Gemini -> Cloudflare
  - TTS: Kokoro -> Edge-TTS
  - Images: Flux Schnell -> SDXL
  - Avatars: MuseTalk
- **Scene Decision Engine:** Intelligently chooses between Avatar, Stock Videos, AI Images, or Text Cards depending on the scene (e.g. Hooks and Twists use the Avatar, while Setup uses realistic Stock Videos).
- **Caching:** Hashes prompts/audio to prevent regenerating identical assets.

## 📁 Setup

1. **Copy `.env.example` to `.env`** and configure your settings. Ensure `COST_MODE=zero` and `ALLOW_PAID_APIS=false` are set if you want a free run.
2. **Place your assets:**
   - **Avatar Base Video/Image:** Place tomorrow's recorded base video or image into `assets/avatar_base/`. The old `my_face.jpg` is currently here.
   - **Voice Reference:** Place your voice reference in `assets/voice_reference/`. The old `my_voice.wav` is here.

## 💻 Usage

### Dry Run
Validate the configuration, folder structures, models, and providers without generating any outputs or spending computation time:

```bash
python -m app.main --dry-run
```

### Full Pipeline Run
Run the entire pipeline end-to-end to generate a story, plan scenes, generate assets, and compose the video:

```bash
python -m app.main --topic "A surprising bank robbery twist"
```

## 🧠 Architecture Overview

- **`app/`**: Core configuration, logging, and orchestrator.
- **`pipelines/`**: Step-by-step logic (Story, Director, Voice, Avatar, Asset, Caption, Video, Quality).
- **`providers/`**: Base classes and specific implementations for different AI tools.
- **`schemas/`**: Pydantic/Dataclass schemas for data integrity.
- **`cache/`**: Reusable generated assets.
- **`legacy_v1/`**: Archive of the old v1 scripts and outputs.

**Important**: Do not hardcode API keys, and avoid random web scraping!
