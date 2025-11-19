"""
Installation verification script for Crop Disease Detector
Run this script to verify that all components are installed correctly.
"""
import sys
import importlib
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def check_python_version():
    """Check Python version"""
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")

    if version.major >= 3 and version.minor >= 9:
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python 3.9 or higher is required")
        return False

def check_package(package_name, import_name=None):
    """Check if a package is installed"""
    if import_name is None:
        import_name = package_name

    try:
        module = importlib.import_module(import_name)
        version = getattr(module, '__version__', 'unknown')
        print(f"✅ {package_name:20s} - Version: {version}")
        return True
    except ImportError:
        print(f"❌ {package_name:20s} - NOT INSTALLED")
        return False

def check_dependencies():
    """Check all required dependencies"""
    print_header("Checking Required Packages")

    packages = [
        ("PyQt6", "PyQt6.QtCore"),
        ("TensorFlow", "tensorflow"),
        ("NumPy", "numpy"),
        ("OpenCV", "cv2"),
        ("Pillow", "PIL"),
        ("SQLAlchemy", "sqlalchemy"),
        ("ReportLab", "reportlab"),
        ("Pandas", "pandas"),
        ("scikit-learn", "sklearn"),
    ]

    results = []
    for package_name, import_name in packages:
        result = check_package(package_name, import_name)
        results.append(result)

    return all(results)

def check_project_files():
    """Check if all project files exist"""
    print_header("Checking Project Files")

    files = [
        "main.py",
        "main_window.py",
        "ui_components.py",
        "model.py",
        "database.py",
        "export_utils.py",
        "config.py",
        "requirements.txt",
        "README.md",
    ]

    results = []
    for file in files:
        path = Path(file)
        if path.exists():
            print(f"✅ {file}")
            results.append(True)
        else:
            print(f"❌ {file} - NOT FOUND")
            results.append(False)

    return all(results)

def check_directories():
    """Check if required directories can be created"""
    print_header("Checking Directories")

    try:
        import config

        directories = [
            config.MODELS_DIR,
            config.DATA_DIR,
            config.EXPORTS_DIR,
            config.LOGS_DIR,
            config.TEMP_DIR,
            config.DATABASE_DIR,
        ]

        for directory in directories:
            if directory.exists():
                print(f"✅ {directory.name:15s} - {directory}")
            else:
                print(f"ℹ️  {directory.name:15s} - Will be created on first run")

        return True

    except Exception as e:
        print(f"❌ Error checking directories: {e}")
        return False

def check_model_loading():
    """Check if model can be loaded"""
    print_header("Checking AI Model")

    try:
        from model import CropDiseaseModel

        print("Creating model instance...")
        model = CropDiseaseModel()

        print(f"✅ Model initialized successfully")
        print(f"   - Number of classes: {len(model.classes)}")
        print(f"   - Input size: {model.input_size}")

        return True

    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False

def check_database():
    """Check if database can be created"""
    print_header("Checking Database")

    try:
        from database import Database

        print("Creating database instance...")
        db = Database()

        print("✅ Database initialized successfully")
        print(f"   - Database path: {db.engine.url}")

        # Test database operations
        stats = db.get_statistics()
        print(f"   - Total records: {stats['total']}")

        db.close()
        return True

    except Exception as e:
        print(f"❌ Error with database: {e}")
        return False

def check_export_functionality():
    """Check if export functionality works"""
    print_header("Checking Export Functionality")

    try:
        from export_utils import ExportManager

        print("Creating export manager...")
        export_manager = ExportManager()

        print("✅ Export manager initialized successfully")
        return True

    except Exception as e:
        print(f"❌ Error with export functionality: {e}")
        return False

def run_comprehensive_test():
    """Run all tests"""
    print_header("CROP DISEASE DETECTOR - Installation Verification")
    print("This script will verify that all components are installed correctly.")

    results = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "Project Files": check_project_files(),
        "Directories": check_directories(),
        "AI Model": check_model_loading(),
        "Database": check_database(),
        "Export Functionality": check_export_functionality(),
    }

    # Summary
    print_header("VERIFICATION SUMMARY")

    for test_name, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name:25s} {status}")

    print("\n" + "=" * 60)

    if all(results.values()):
        print("\n🎉 All tests passed! Installation is complete and working.\n")
        print("You can now run the application using:")
        print("  python main.py")
        print("\nOr build the executable using:")
        print("  python build.py")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.\n")
        print("To fix issues:")
        print("1. Install missing packages: pip install -r requirements.txt")
        print("2. Ensure all project files are present")
        print("3. Check the error messages for specific issues")

    print("\n" + "=" * 60)

    return all(results.values())

if __name__ == "__main__":
    success = run_comprehensive_test()
    sys.exit(0 if success else 1)
