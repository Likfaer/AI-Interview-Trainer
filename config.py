# config.py — все настройки проекта
LM_STUDIO_URL  = "http://localhost:1234/v1/chat/completions"
WHISPER_MODEL  = "medium"   # base | medium | large-v2
WHISPER_DEVICE = "cpu"      # cpu — не трогает VRAM под LLM
SAMPLE_RATE    = 16000
TEMPERATURE    = 0.7
MAX_TOKENS     = 300

import os
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"