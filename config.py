import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw_feedback"
VECTOR_DB_DIR = DATA_DIR / "vector_store"
DB_PATH = DATA_DIR / "discovery_engine.db"

# Ensure data directories exist
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)

# Database Config
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DB_PATH}")

# LLM & Embedding Settings
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "all-MiniLM-L6-v2")

# Social API Credentials
REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID", "")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET", "")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT", "antigravity_discovery_agent/1.0")
TWITTER_BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN", "")

# Clustering Hyperparameters (UMAP + HDBSCAN)
UMAP_N_NEIGHBORS = 15
UMAP_N_COMPONENTS = 2
UMAP_MIN_DIST = 0.1
HDBSCAN_MIN_CLUSTER_SIZE = 4
HDBSCAN_MIN_SAMPLES = 2

# Validation & Confidence Scoring Weights
CONFIDENCE_WEIGHT_FREQUENCY = 0.35
CONFIDENCE_WEIGHT_CROSS_SOURCE = 0.35
CONFIDENCE_WEIGHT_SENTIMENT = 0.15
CONFIDENCE_WEIGHT_FRESHNESS = 0.15

# Supported Quick Commerce Platforms
TARGET_BRAND = "Blinkit"
ECOSYSTEM_BRANDS = ["Blinkit", "Zepto", "Instamart", "BigBasket", "Amazon Fresh"]

# Categories Monitored
PRODUCT_CATEGORIES = [
    "Groceries & Fresh",
    "Snacks & Beverages",
    "Household & Cleaning",
    "Beauty & Personal Care",
    "Electronics & Appliances",
    "Stationery & Office",
    "Home & Kitchen",
    "Toys & Games",
    "Pet Care"
]
