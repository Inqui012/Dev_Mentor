import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    OBSIDIAN_VAUILT_PATH = os.getenv("OBSIDIAN_VAUILT_PATH")
    MODEL_NAME = "gemma-4-31b-it"

if not Config.GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY가 .env 파일에 설정되지 않았습니다.")