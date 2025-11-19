"""
Demo script for Crop Disease Detector
Demonstrates programmatic usage of the detection system without GUI
"""
import sys
from pathlib import Path
import logging
from model import CropDiseaseModel
from database import Database
from export_utils import ExportManager
import config

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def demo_detection(image_path):
    """
    Demonstrate disease detection on a single image

    Args:
        image_path: Path to the image file
    """
    logger.info("=" * 60)
    logger.info("CROP DISEASE DETECTOR - Demo Script")
    logger.info("=" * 60)

    # Check if image exists
    image_path = Path(image_path)
    if not image_path.exists():
        logger.error(f"Image not found: {image_path}")
        return

    logger.info(f"Loading image: {image_path.name}")

    # Initialize model
    logger.info("Initializing AI model...")
    model = CropDiseaseModel()
    logger.info("Model loaded successfully!")

    # Run prediction
    logger.info("Running disease detection...")
    result = model.predict(str(image_path))

    # Display results
    logger.info("\n" + "=" * 60)
    logger.info("DETECTION RESULTS")
    logger.info("=" * 60)

    disease = result['disease'].replace('___', ' - ').replace('_', ' ')
    confidence = result['confidence'] * 100

    logger.info(f"Disease Detected: {disease}")
    logger.info(f"Confidence: {confidence:.2f}%")
    logger.info(f"Crop Type: {result['crop_type']}")
    logger.info(f"Severity: {result.get('severity', 'Unknown')}")

    logger.info("\nDescription:")
    logger.info(f"  {result.get('description', 'N/A')}")

    logger.info("\nRecommended Treatment:")
    logger.info(f"  {result.get('treatment', 'N/A')}")

    # Top 5 predictions
    if 'top5' in result:
        logger.info("\n" + "-" * 60)
        logger.info("Top 5 Predictions:")
        logger.info("-" * 60)

        for i, pred in enumerate(result['top5'], 1):
            pred_disease = pred['disease'].replace('___', ' - ').replace('_', ' ')
            pred_conf = pred['confidence'] * 100
            logger.info(f"{i}. {pred_disease:40s} {pred_conf:6.2f}%")

    return result

def demo_database_operations(image_path, result):
    """
    Demonstrate database operations

    Args:
        image_path: Path to the image
        result: Detection result
    """
    logger.info("\n" + "=" * 60)
    logger.info("DATABASE OPERATIONS DEMO")
    logger.info("=" * 60)

    # Initialize database
    db = Database()

    # Save detection
    logger.info("Saving detection to database...")
    detection_id = db.add_detection(
        image_path=str(image_path),
        image_name=image_path.name,
        disease=result['disease'],
        confidence=result['confidence'],
        crop_type=result['crop_type'],
        severity=result.get('severity', 'Unknown'),
        notes="Demo detection"
    )
    logger.info(f"✅ Detection saved with ID: {detection_id}")

    # Get statistics
    stats = db.get_statistics()
    logger.info(f"\nDatabase Statistics:")
    logger.info(f"  Total detections: {stats['total']}")

    # Get all detections
    detections = db.get_all_detections()
    logger.info(f"  Recent detections: {len(detections)}")

    if detections:
        logger.info("\nMost Recent Detection:")
        latest = detections[0]
        logger.info(f"  ID: {latest.id}")
        logger.info(f"  Disease: {latest.detected_disease}")
        logger.info(f"  Confidence: {latest.confidence * 100:.2f}%")
        logger.info(f"  Timestamp: {latest.timestamp}")

    db.close()

def demo_export_operations(image_path, result):
    """
    Demonstrate export operations

    Args:
        image_path: Path to the image
        result: Detection result
    """
    logger.info("\n" + "=" * 60)
    logger.info("EXPORT OPERATIONS DEMO")
    logger.info("=" * 60)

    # Initialize export manager
    export_manager = ExportManager()

    # Create exports directory
    config.EXPORTS_DIR.mkdir(exist_ok=True)

    # Export PDF
    pdf_path = config.EXPORTS_DIR / f"demo_report_{image_path.stem}.pdf"
    logger.info(f"Exporting PDF report to: {pdf_path}")

    try:
        export_manager.export_single_detection_pdf(
            str(pdf_path),
            str(image_path),
            result
        )
        logger.info(f"✅ PDF report created successfully!")
    except Exception as e:
        logger.error(f"❌ Error creating PDF: {e}")

    # Export history (if there's data)
    db = Database()
    detections = db.get_all_detections()

    if detections:
        csv_path = config.EXPORTS_DIR / "demo_history.csv"
        logger.info(f"Exporting history to CSV: {csv_path}")

        try:
            export_manager.export_history_csv(str(csv_path), detections)
            logger.info(f"✅ CSV export created successfully!")
        except Exception as e:
            logger.error(f"❌ Error creating CSV: {e}")

    db.close()

def create_sample_test_image():
    """
    Create a sample test image for demonstration
    Returns path to a simple test image
    """
    logger.info("Creating sample test image...")

    try:
        import numpy as np
        from PIL import Image

        # Create a simple gradient image
        img_array = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)

        # Add some pattern to make it look more like a leaf
        for i in range(224):
            for j in range(224):
                # Simple green-ish gradient
                img_array[i, j] = [
                    int(50 + (i / 224) * 100),    # R
                    int(100 + (i / 224) * 150),   # G
                    int(50 + (j / 224) * 100)     # B
                ]

        # Create data directory
        config.DATA_DIR.mkdir(exist_ok=True)

        # Save image
        test_image_path = config.DATA_DIR / "test_sample.jpg"
        Image.fromarray(img_array).save(test_image_path)

        logger.info(f"✅ Sample image created: {test_image_path}")
        return test_image_path

    except Exception as e:
        logger.error(f"Error creating sample image: {e}")
        return None

def main():
    """Main demo function"""
    print("\n" + "=" * 60)
    print("  CROP DISEASE DETECTOR - DEMO SCRIPT")
    print("=" * 60)
    print("\nThis script demonstrates the programmatic usage of the")
    print("Crop Disease Detector without launching the GUI.\n")

    # Check for command line argument
    if len(sys.argv) > 1:
        image_path = Path(sys.argv[1])
    else:
        logger.info("No image path provided. Creating sample test image...")
        image_path = create_sample_test_image()

        if image_path is None:
            logger.error("Failed to create sample image.")
            return

    # Run demonstrations
    try:
        # 1. Detection demo
        result = demo_detection(image_path)

        if result:
            # 2. Database operations demo
            demo_database_operations(image_path, result)

            # 3. Export operations demo
            demo_export_operations(image_path, result)

        # Final summary
        logger.info("\n" + "=" * 60)
        logger.info("DEMO COMPLETED SUCCESSFULLY!")
        logger.info("=" * 60)
        logger.info("\nNext steps:")
        logger.info("1. Run the GUI application: python main.py")
        logger.info("2. Check exported files in: exports/")
        logger.info("3. View database at: database/crop_diseases.db")
        logger.info("4. Check logs at: logs/app.log")

    except Exception as e:
        logger.error(f"\n❌ Demo failed with error: {e}", exc_info=True)
        logger.error("\nPlease ensure all dependencies are installed:")
        logger.error("  pip install -r requirements.txt")

if __name__ == "__main__":
    main()
