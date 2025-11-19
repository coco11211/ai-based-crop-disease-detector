# Installation Guide - Crop Disease Detector

This guide provides detailed installation instructions for the Crop Disease Detector application on Windows 11.

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Installation Methods](#installation-methods)
3. [Installation Steps](#installation-steps)
4. [Troubleshooting](#troubleshooting)
5. [Verification](#verification)

---

## System Requirements

### Minimum Requirements

- **Operating System:** Windows 10 version 1809 or later, Windows 11
- **Processor:** Intel Core i3 or AMD equivalent (2.0 GHz or faster)
- **RAM:** 4 GB
- **Storage:** 2 GB free space
- **Display:** 1280x720 resolution
- **Graphics:** DirectX 11 compatible graphics card

### Recommended Requirements

- **Operating System:** Windows 11
- **Processor:** Intel Core i5 or AMD Ryzen 5 (3.0 GHz or faster)
- **RAM:** 8 GB or more
- **Storage:** 5 GB free space (SSD preferred)
- **Display:** 1920x1080 resolution or higher
- **Graphics:** Dedicated GPU with 2GB VRAM

---

## Installation Methods

There are two ways to install and run the Crop Disease Detector:

### Method 1: Using Pre-built Executable (Recommended for End Users)

**Pros:**
- No Python installation required
- Simple double-click to run
- All dependencies included
- Faster startup

**Cons:**
- Larger file size
- Cannot modify source code easily

### Method 2: Running from Source (Recommended for Developers)

**Pros:**
- Full access to source code
- Easy to modify and customize
- Smaller download size
- Can contribute to development

**Cons:**
- Requires Python installation
- Need to manage dependencies
- Slightly longer startup time

---

## Installation Steps

### Method 1: Pre-built Executable Installation

#### Step 1: Download

1. Go to the [Releases page](https://github.com/yourusername/ai-based-crop-disease-detector/releases)
2. Download the latest `CropDiseaseDetector-v1.0.0-windows.zip` file

#### Step 2: Extract

1. Right-click the downloaded ZIP file
2. Select "Extract All..."
3. Choose a destination folder (e.g., `C:\Program Files\CropDiseaseDetector`)
4. Click "Extract"

#### Step 3: Run

1. Navigate to the extracted folder
2. Double-click `CropDiseaseDetector.exe`
3. If Windows SmartScreen appears:
   - Click "More info"
   - Click "Run anyway"

#### Step 4: Create Desktop Shortcut (Optional)

1. Right-click `CropDiseaseDetector.exe`
2. Select "Send to" > "Desktop (create shortcut)"

---

### Method 2: Installation from Source

#### Step 1: Install Python

1. **Download Python:**
   - Visit https://www.python.org/downloads/
   - Download Python 3.9 or higher (3.10 or 3.11 recommended)

2. **Install Python:**
   - Run the installer
   - ✅ **IMPORTANT:** Check "Add Python to PATH"
   - Click "Install Now"
   - Wait for installation to complete

3. **Verify Installation:**
   ```bash
   python --version
   ```
   Should output: `Python 3.x.x`

#### Step 2: Download Source Code

**Option A: Using Git**
```bash
git clone https://github.com/yourusername/ai-based-crop-disease-detector.git
cd ai-based-crop-disease-detector
```

**Option B: Download ZIP**
1. Go to the repository page
2. Click "Code" > "Download ZIP"
3. Extract the ZIP file
4. Open Command Prompt in the extracted folder

#### Step 3: Install Dependencies

**Option A: Using Batch Script (Easiest)**
```bash
install_dependencies.bat
```

**Option B: Using pip Directly**
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

**Option C: Using Virtual Environment (Recommended for Developers)**
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

#### Step 4: Run the Application

**Option A: Using Batch Script**
```bash
run.bat
```

**Option B: Using Python Directly**
```bash
python main.py
```

---

## Troubleshooting

### Common Issues and Solutions

#### Issue 1: "Python is not recognized as an internal or external command"

**Solution:**
- Python is not in your system PATH
- Reinstall Python and check "Add Python to PATH"
- Or manually add Python to PATH:
  1. Search "Environment Variables" in Windows
  2. Edit "Path" under System Variables
  3. Add Python installation directory (e.g., `C:\Python310\`)

#### Issue 2: "pip is not recognized..."

**Solution:**
```bash
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

#### Issue 3: TensorFlow Installation Fails

**Solution:**
```bash
# Install TensorFlow CPU version
pip install tensorflow-cpu==2.15.0

# Or use specific wheel for Windows
pip install tensorflow==2.15.0 --only-binary :all:
```

#### Issue 4: PyQt6 Installation Issues

**Solution:**
```bash
# Try installing PyQt6 separately
pip install PyQt6 --force-reinstall

# Or try PyQt5 as alternative (requires code changes)
pip install PyQt5
```

#### Issue 5: "ImportError: DLL load failed"

**Solution:**
- Install Microsoft Visual C++ Redistributable:
  - Download from: https://aka.ms/vs/17/release/vc_redist.x64.exe
  - Run the installer

#### Issue 6: Application Crashes on Startup

**Solution:**
1. Check logs in `logs/app.log`
2. Ensure all dependencies are installed:
   ```bash
   pip install -r requirements.txt --force-reinstall
   ```
3. Try deleting cache:
   - Delete `__pycache__` folders
   - Delete `*.pyc` files

#### Issue 7: Model File Not Found

**Solution:**
- The model is created automatically on first run
- Ensure you have write permissions in the application directory
- Check `models/` folder exists

#### Issue 8: Database Errors

**Solution:**
```bash
# Delete existing database and let it recreate
del database\crop_diseases.db
```

#### Issue 9: Export PDF Fails

**Solution:**
```bash
# Reinstall reportlab
pip install reportlab --force-reinstall
```

#### Issue 10: High DPI Display Issues

**Solution:**
- Right-click `CropDiseaseDetector.exe` or `python.exe`
- Properties > Compatibility
- Click "Change high DPI settings"
- Check "Override high DPI scaling behavior"
- Select "Application" from dropdown

---

## Verification

### Verify Installation Success

1. **Application Starts:**
   - Main window appears without errors
   - All tabs are visible (Detection, History, About)

2. **Load Test Image:**
   - Try loading a sample image
   - Check if image displays correctly

3. **Run Detection:**
   - Click "Detect Disease" button
   - Verify results appear (may take 5-10 seconds on first run)

4. **Check Logs:**
   - Navigate to `logs/` folder
   - Open `app.log`
   - Verify no critical errors

### System Verification Commands

```bash
# Check Python version
python --version

# Check pip version
pip --version

# List installed packages
pip list

# Verify specific packages
pip show tensorflow
pip show PyQt6
pip show opencv-python
```

---

## Building Executable

If you want to create your own executable:

### Step 1: Install PyInstaller

```bash
pip install pyinstaller
```

### Step 2: Run Build Script

```bash
python build.py
```

### Step 3: Find Executable

- Executable will be in `dist/` folder
- File: `CropDiseaseDetector.exe`

### Build Configuration

Edit `build.py` to customize:
- Application name
- Icon file
- Additional data files
- Hidden imports

---

## Uninstallation

### For Executable Version

1. Delete the application folder
2. Delete desktop shortcut (if created)
3. Delete any exported files or reports

### For Source Version

1. Deactivate virtual environment (if used):
   ```bash
   deactivate
   ```
2. Delete the project folder
3. (Optional) Uninstall Python if not needed for other projects

---

## Additional Resources

- **Documentation:** See `README.md`
- **GitHub Issues:** Report problems or ask questions
- **Python Documentation:** https://docs.python.org/
- **PyQt6 Documentation:** https://doc.qt.io/qtforpython/
- **TensorFlow Documentation:** https://www.tensorflow.org/

---

## Support

If you encounter issues not covered here:

1. Check the `logs/app.log` file for detailed error messages
2. Search existing GitHub issues
3. Create a new issue with:
   - Your Windows version
   - Python version
   - Full error message
   - Steps to reproduce

---

**Last Updated:** 2024
**Version:** 1.0.0
