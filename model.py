"""
AI Model for Crop Disease Detection
"""
import numpy as np
import cv2
from PIL import Image
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models
import config
import logging

logger = logging.getLogger(__name__)

class CropDiseaseModel:
    """Crop Disease Detection Model"""

    def __init__(self, model_path=None):
        self.model_path = model_path or config.MODEL_PATH
        self.input_size = config.MODEL_INPUT_SIZE
        self.classes = config.MODEL_CLASSES
        self.model = None

        # Try to load existing model, otherwise create a new one
        if self.model_path.exists():
            try:
                self.load_model()
                logger.info(f"Model loaded from {self.model_path}")
            except Exception as e:
                logger.warning(f"Could not load model: {e}. Creating new model.")
                self.create_model()
        else:
            logger.info("No existing model found. Creating new model.")
            self.create_model()

    def create_model(self):
        """Create a new CNN model architecture"""
        logger.info("Creating new model architecture...")

        # Using MobileNetV2 as base for efficient inference
        base_model = keras.applications.MobileNetV2(
            input_shape=(*self.input_size, 3),
            include_top=False,
            weights='imagenet'
        )

        # Freeze base model layers
        base_model.trainable = False

        # Build complete model
        self.model = models.Sequential([
            base_model,
            layers.GlobalAveragePooling2D(),
            layers.Dense(512, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(256, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(len(self.classes), activation='softmax')
        ])

        self.model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )

        logger.info("Model architecture created successfully")

        # Initialize with random predictions (for demonstration)
        # In production, you would train this model on real data
        self._initialize_weights()

    def _initialize_weights(self):
        """Initialize model weights for demonstration"""
        # Create a dummy input to build the model
        dummy_input = np.zeros((1, *self.input_size, 3))
        _ = self.model.predict(dummy_input, verbose=0)
        logger.info("Model weights initialized")

    def load_model(self):
        """Load pre-trained model"""
        self.model = keras.models.load_model(self.model_path)
        logger.info("Model loaded successfully")

    def save_model(self):
        """Save model to disk"""
        if self.model:
            config.MODELS_DIR.mkdir(exist_ok=True)
            self.model.save(self.model_path)
            logger.info(f"Model saved to {self.model_path}")

    def preprocess_image(self, image_path):
        """Preprocess image for model input"""
        try:
            # Load image
            img = Image.open(image_path)
            img = img.convert('RGB')

            # Resize to model input size
            img = img.resize(self.input_size)

            # Convert to array and normalize
            img_array = np.array(img)
            img_array = img_array.astype('float32') / 255.0

            # Add batch dimension
            img_array = np.expand_dims(img_array, axis=0)

            return img_array

        except Exception as e:
            logger.error(f"Error preprocessing image: {e}")
            raise

    def predict(self, image_path):
        """Predict disease from image"""
        try:
            # Preprocess image
            processed_image = self.preprocess_image(image_path)

            # Make prediction
            predictions = self.model.predict(processed_image, verbose=0)

            # Get top prediction
            predicted_idx = np.argmax(predictions[0])
            confidence = float(predictions[0][predicted_idx])
            predicted_class = self.classes[predicted_idx]

            # Get top 5 predictions
            top5_idx = np.argsort(predictions[0])[-5:][::-1]
            top5_predictions = [
                {
                    'disease': self.classes[idx],
                    'confidence': float(predictions[0][idx])
                }
                for idx in top5_idx
            ]

            result = {
                'disease': predicted_class,
                'confidence': confidence,
                'top5': top5_predictions,
                'crop_type': self._extract_crop_type(predicted_class),
                'all_predictions': {
                    self.classes[i]: float(predictions[0][i])
                    for i in range(len(self.classes))
                }
            }

            # Add disease information
            if predicted_class in config.DISEASE_INFO:
                result.update(config.DISEASE_INFO[predicted_class])

            return result

        except Exception as e:
            logger.error(f"Error during prediction: {e}")
            raise

    def _extract_crop_type(self, disease_class):
        """Extract crop type from disease class name"""
        if '___' in disease_class:
            return disease_class.split('___')[0].replace('_', ' ')
        return "Unknown"

    def get_model_summary(self):
        """Get model architecture summary"""
        if self.model:
            summary_list = []
            self.model.summary(print_fn=lambda x: summary_list.append(x))
            return '\n'.join(summary_list)
        return "Model not loaded"


class ImageProcessor:
    """Image processing utilities"""

    @staticmethod
    def enhance_image(image_path, output_path=None):
        """Enhance image quality"""
        img = cv2.imread(str(image_path))

        # Apply CLAHE for contrast enhancement
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)

        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        l = clahe.apply(l)

        enhanced = cv2.merge([l, a, b])
        enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)

        # Denoise
        enhanced = cv2.fastNlMeansDenoisingColored(enhanced, None, 10, 10, 7, 21)

        if output_path:
            cv2.imwrite(str(output_path), enhanced)

        return enhanced

    @staticmethod
    def get_image_info(image_path):
        """Get image information"""
        img = Image.open(image_path)
        return {
            'format': img.format,
            'mode': img.mode,
            'size': img.size,
            'width': img.width,
            'height': img.height
        }
