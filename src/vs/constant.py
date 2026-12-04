import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
DATA_DIR = Path(os.environ.get("DATA_PATH"))
RAW_DIR = DATA_DIR / "rawdata"
DERIV_DIR = DATA_DIR / "derivatives"
PROJECT_ROOT = Path(__file__).resolve().parents[2]