
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = BASE_DIR / "data"
UPLOAD_DIR = DATA_DIR / "uploads"

# Create upload directory if it doesn't exist
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Application settings
APP_NAME = "DataVigil AI"
APP_VERSION = "1.0.0"

PAGE_TITLE = "DataVigil AI - Intelligent Data Quality Platform"
PAGE_ICON = "🛡️"
LAYOUT = "wide"

# Supported file formats
SUPPORTED_FILE_TYPES = ["csv", "xlsx", "xls"]

# Maximum upload size in MB
MAX_UPLOAD_SIZE_MB = 200

# Machine learning settings
RANDOM_STATE = 42
CONTAMINATION = 0.05
