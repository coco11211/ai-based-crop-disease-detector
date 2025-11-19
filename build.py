"""
Build script for creating Windows executable
"""
import PyInstaller.__main__
import shutil
from pathlib import Path
import config

def build_executable():
    """Build Windows executable using PyInstaller"""

    print(f"Building {config.APP_NAME} v{config.APP_VERSION}...")
    print("=" * 60)

    # Clean previous builds
    dist_dir = Path('dist')
    build_dir = Path('build')

    if dist_dir.exists():
        shutil.rmtree(dist_dir)
        print("Cleaned dist directory")

    if build_dir.exists():
        shutil.rmtree(build_dir)
        print("Cleaned build directory")

    # PyInstaller arguments
    args = [
        'main.py',                              # Main script
        '--name=CropDiseaseDetector',           # Executable name
        '--windowed',                           # No console window
        '--onefile',                            # Single executable
        '--icon=NONE',                          # No icon (can add later)
        '--add-data=config.py:.',               # Include config
        '--add-data=models:models',             # Include models directory
        '--add-data=data:data',                 # Include data directory
        '--hidden-import=tensorflow',           # Ensure TensorFlow is included
        '--hidden-import=PyQt6',                # Ensure PyQt6 is included
        '--hidden-import=PIL',                  # Ensure PIL is included
        '--hidden-import=cv2',                  # Ensure OpenCV is included
        '--hidden-import=sqlalchemy',           # Ensure SQLAlchemy is included
        '--collect-all=tensorflow',             # Collect all TensorFlow files
        '--collect-all=keras',                  # Collect all Keras files
        '--noconfirm',                          # Overwrite without asking
    ]

    print("\nRunning PyInstaller...")
    PyInstaller.__main__.run(args)

    print("\n" + "=" * 60)
    print("Build complete!")
    print(f"Executable location: {dist_dir / 'CropDiseaseDetector.exe'}")
    print("=" * 60)


if __name__ == "__main__":
    build_executable()
