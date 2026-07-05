import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    VAUILT_PATH = os.getenv("VAUILT_PATH")
    CODE_PATH = os.getenv("CODE_PATH")
    IGNORE_DIRS = os.getenv("IGNORE_DIRS") 
    IGNORE_FILES = os.getenv("IGNORE_FILES")
    

if not Config.GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY가 .env 파일에 설정되지 않았습니다.")