"""
Configuration settings for Crop Disease Detector
"""
import os
from pathlib import Path

# Application Info
APP_NAME = "Crop Disease Detector"
APP_VERSION = "1.0.0"
APP_AUTHOR = "AI Agriculture Team"

# Paths
BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR / "models"
DATA_DIR = BASE_DIR / "data"
EXPORTS_DIR = BASE_DIR / "exports"
LOGS_DIR = BASE_DIR / "logs"
TEMP_DIR = BASE_DIR / "temp"
DATABASE_DIR = BASE_DIR / "database"

# Create directories if they don't exist
for directory in [MODELS_DIR, DATA_DIR, EXPORTS_DIR, LOGS_DIR, TEMP_DIR, DATABASE_DIR]:
    directory.mkdir(exist_ok=True)

# Database
DATABASE_PATH = DATABASE_DIR / "crop_diseases.db"

# Model Configuration
MODEL_PATH = MODELS_DIR / "crop_disease_model.h5"
MODEL_INPUT_SIZE = (224, 224)
MODEL_CLASSES = [
    "Apple___Apple_scab",
    "Apple___Black_rot",
    "Apple___Cedar_apple_rust",
    "Apple___healthy",
    "Corn_(maize)___Cercospora_leaf_spot",
    "Corn_(maize)___Common_rust",
    "Corn_(maize)___Northern_Leaf_Blight",
    "Corn_(maize)___healthy",
    "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "Grape___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy"
]

# Disease Information
DISEASE_INFO = {
    "Apple___Apple_scab": {
        "description": "Fungal disease causing dark, scabby lesions on leaves and fruit.",
        "treatment": "Apply fungicides; remove infected leaves; ensure good air circulation.",
        "severity": "Moderate"
    },
    "Apple___Black_rot": {
        "description": "Fungal disease causing leaf spots, fruit rot, and limb cankers.",
        "treatment": "Prune infected areas; apply fungicides; remove mummified fruit.",
        "severity": "High"
    },
    "Apple___Cedar_apple_rust": {
        "description": "Fungal disease causing yellow-orange spots on leaves.",
        "treatment": "Remove nearby cedar trees; apply fungicides in spring.",
        "severity": "Moderate"
    },
    "Apple___healthy": {
        "description": "No disease detected. Plant appears healthy.",
        "treatment": "Continue regular maintenance and monitoring.",
        "severity": "None"
    },
    "Corn_(maize)___Cercospora_leaf_spot": {
        "description": "Fungal disease causing gray leaf spots with purple borders.",
        "treatment": "Crop rotation; apply fungicides; use resistant varieties.",
        "severity": "Moderate"
    },
    "Corn_(maize)___Common_rust": {
        "description": "Fungal disease producing circular to elongated brown pustules.",
        "treatment": "Plant resistant hybrids; apply fungicides if severe.",
        "severity": "Low to Moderate"
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "description": "Fungal disease causing long gray-green lesions on leaves.",
        "treatment": "Crop rotation; tillage; use resistant hybrids.",
        "severity": "High"
    },
    "Corn_(maize)___healthy": {
        "description": "No disease detected. Plant appears healthy.",
        "treatment": "Continue regular maintenance and monitoring.",
        "severity": "None"
    },
    "Grape___Black_rot": {
        "description": "Fungal disease causing black rotted fruit and leaf spots.",
        "treatment": "Remove infected material; apply fungicides; improve air flow.",
        "severity": "High"
    },
    "Grape___Esca_(Black_Measles)": {
        "description": "Fungal disease causing leaf discoloration and fruit spots.",
        "treatment": "Prune infected wood; no effective chemical treatment available.",
        "severity": "High"
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "description": "Fungal disease causing angular brown spots on leaves.",
        "treatment": "Remove infected leaves; apply fungicides; ensure good drainage.",
        "severity": "Moderate"
    },
    "Grape___healthy": {
        "description": "No disease detected. Plant appears healthy.",
        "treatment": "Continue regular maintenance and monitoring.",
        "severity": "None"
    },
    "Potato___Early_blight": {
        "description": "Fungal disease causing concentric ring patterns on leaves.",
        "treatment": "Crop rotation; apply fungicides; remove infected plants.",
        "severity": "Moderate"
    },
    "Potato___Late_blight": {
        "description": "Devastating disease causing rapid plant death and tuber rot.",
        "treatment": "Apply fungicides preventively; destroy infected plants immediately.",
        "severity": "Critical"
    },
    "Potato___healthy": {
        "description": "No disease detected. Plant appears healthy.",
        "treatment": "Continue regular maintenance and monitoring.",
        "severity": "None"
    },
    "Tomato___Bacterial_spot": {
        "description": "Bacterial disease causing small dark spots on leaves and fruit.",
        "treatment": "Use disease-free seeds; apply copper-based bactericides.",
        "severity": "Moderate"
    },
    "Tomato___Early_blight": {
        "description": "Fungal disease causing brown spots with concentric rings.",
        "treatment": "Remove infected leaves; apply fungicides; mulch around plants.",
        "severity": "Moderate"
    },
    "Tomato___Late_blight": {
        "description": "Devastating disease causing rapid plant collapse.",
        "treatment": "Apply fungicides preventively; remove infected plants.",
        "severity": "Critical"
    },
    "Tomato___Leaf_Mold": {
        "description": "Fungal disease causing yellow spots on upper leaf surfaces.",
        "treatment": "Improve ventilation; reduce humidity; apply fungicides.",
        "severity": "Moderate"
    },
    "Tomato___Septoria_leaf_spot": {
        "description": "Fungal disease causing small circular spots with gray centers.",
        "treatment": "Remove infected leaves; apply fungicides; avoid overhead watering.",
        "severity": "Moderate"
    },
    "Tomato___Spider_mites": {
        "description": "Pest causing stippling, yellowing, and webbing on leaves.",
        "treatment": "Apply miticides; increase humidity; use predatory mites.",
        "severity": "Moderate"
    },
    "Tomato___Target_Spot": {
        "description": "Fungal disease causing concentric ring patterns on leaves.",
        "treatment": "Crop rotation; apply fungicides; remove plant debris.",
        "severity": "Moderate"
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "description": "Viral disease causing upward leaf curling and yellowing.",
        "treatment": "Control whiteflies; remove infected plants; use resistant varieties.",
        "severity": "High"
    },
    "Tomato___Tomato_mosaic_virus": {
        "description": "Viral disease causing mottled leaves and reduced fruit quality.",
        "treatment": "Remove infected plants; disinfect tools; use resistant varieties.",
        "severity": "High"
    },
    "Tomato___healthy": {
        "description": "No disease detected. Plant appears healthy.",
        "treatment": "Continue regular maintenance and monitoring.",
        "severity": "None"
    }
}

# UI Settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
THEME_COLOR = "#2E7D32"  # Green
ACCENT_COLOR = "#66BB6A"
ERROR_COLOR = "#D32F2F"
WARNING_COLOR = "#FFA726"
SUCCESS_COLOR = "#43A047"

# Image Processing
SUPPORTED_FORMATS = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10MB

# Logging
LOG_FILE = LOGS_DIR / "app.log"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_LEVEL = "INFO"
