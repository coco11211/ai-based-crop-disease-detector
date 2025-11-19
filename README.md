# 🌾 Crop Disease Detector

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%2011-blue.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

**An AI-powered desktop application for detecting crop diseases from images**

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Supported Crops & Diseases](#supported-crops--diseases)
- [Installation](#installation)
- [Usage](#usage)
- [Building from Source](#building-from-source)
- [Technical Details](#technical-details)
- [Project Structure](#project-structure)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

---

## 🌟 Overview

**Crop Disease Detector** is a production-ready Windows 11 desktop application that uses deep learning to identify crop diseases from images. Built with PyQt6 and TensorFlow, it provides farmers, agronomists, and agricultural researchers with a powerful tool for early disease detection and treatment recommendations.

### Key Highlights

- ✅ **25+ Disease Classes** across 5 major crops
- ✅ **High Accuracy** using MobileNetV2-based CNN architecture
- ✅ **Real-time Detection** with confidence scores
- ✅ **Treatment Recommendations** for each disease
- ✅ **History Tracking** with SQLite database
- ✅ **Export Functionality** (PDF reports, CSV exports)
- ✅ **Modern UI** with drag-and-drop support
- ✅ **Production Ready** with comprehensive error handling and logging

---

## 🚀 Features

### Core Features

1. **Disease Detection**
   - Upload images via drag-and-drop or file browser
   - Real-time AI-powered disease identification
   - Confidence scores and top-5 predictions
   - Support for JPG, PNG, BMP, and TIFF formats

2. **Disease Information**
   - Detailed disease descriptions
   - Severity ratings (None, Low, Moderate, High, Critical)
   - Recommended treatment plans
   - Crop-specific information

3. **History Management**
   - Automatic detection history logging
   - Searchable database of past detections
   - View detailed records
   - Export history to CSV

4. **Report Generation**
   - Professional PDF reports
   - Include image, results, and recommendations
   - CSV exports for data analysis
   - Customizable report templates

5. **User Interface**
   - Clean, modern design
   - Intuitive drag-and-drop interface
   - Responsive layout
   - Real-time status updates
   - Multi-tab organization

---

## 🌱 Supported Crops & Diseases

### Apple (4 classes)
- Apple Scab
- Black Rot
- Cedar Apple Rust
- Healthy

### Corn/Maize (4 classes)
- Cercospora Leaf Spot
- Common Rust
- Northern Leaf Blight
- Healthy

### Grape (4 classes)
- Black Rot
- Esca (Black Measles)
- Leaf Blight (Isariopsis Leaf Spot)
- Healthy

### Potato (3 classes)
- Early Blight
- Late Blight
- Healthy

### Tomato (10 classes)
- Bacterial Spot
- Early Blight
- Late Blight
- Leaf Mold
- Septoria Leaf Spot
- Spider Mites
- Target Spot
- Yellow Leaf Curl Virus
- Tomato Mosaic Virus
- Healthy

**Total: 25 disease classes**

---

## 💻 Installation

### Prerequisites

- **Operating System:** Windows 11 (or Windows 10)
- **Python:** 3.9 or higher
- **RAM:** 4GB minimum (8GB recommended)
- **Disk Space:** 2GB free space

### Quick Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/ai-based-crop-disease-detector.git
   cd ai-based-crop-disease-detector
   ```

2. **Install dependencies (Windows):**
   ```bash
   install_dependencies.bat
   ```

   Or manually:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   run.bat
   ```

   Or manually:
   ```bash
   python main.py
   ```

### Using Pre-built Executable

1. Download the latest release from the releases page
2. Extract the ZIP file
3. Run `CropDiseaseDetector.exe`
4. No Python installation required!

---

## 📖 Usage

### Basic Workflow

1. **Launch Application**
   - Double-click `CropDiseaseDetector.exe` or run `python main.py`

2. **Load Image**
   - Drag and drop an image onto the upload area
   - Or click to browse and select an image

3. **Detect Disease**
   - Click the "🔍 Detect Disease" button
   - Wait for analysis (typically 1-3 seconds)

4. **View Results**
   - Review the detected disease and confidence score
   - Read disease description and severity
   - Check treatment recommendations
   - View top-5 alternative predictions

5. **Save or Export**
   - Click "💾 Save Result" to store in history
   - Click "📄 Export PDF" to generate a report

### Advanced Features

#### History Management

1. Navigate to the "📊 History" tab
2. View all past detections in a table
3. Double-click any record to view details
4. Export history to CSV for analysis
5. Clear history when needed

#### Exporting Reports

**PDF Report:**
- Contains image, detection results, and recommendations
- Professional formatting
- Suitable for sharing with experts

**CSV Export:**
- Export entire history
- Includes all detection metadata
- Compatible with Excel and data analysis tools

---

## 🔨 Building from Source

### Build Executable

```bash
python build.py
```

This creates a standalone executable in the `dist/` folder using PyInstaller.

### Build Configuration

The build script (`build.py`) includes:
- Single-file executable generation
- Embedded Python interpreter
- All required dependencies
- Model and data files
- No console window (windowed mode)

### Customizing the Build

Edit `build.py` to:
- Add application icon
- Include additional data files
- Modify build parameters
- Change executable name

---

## 🔬 Technical Details

### Architecture

```
┌─────────────────────────────────────┐
│         PyQt6 GUI Layer             │
│  (main_window.py, ui_components.py) │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Application Logic Layer        │
│   (main.py, config.py)              │
└──────────────┬──────────────────────┘
               │
       ┌───────┴────────┐
       │                │
┌──────▼──────┐  ┌─────▼──────┐
│   AI Model   │  │  Database  │
│ (model.py)   │  │(database.py)│
└──────┬───────┘  └─────┬──────┘
       │                │
       │    ┌───────────▼──────┐
       │    │  Export Manager  │
       │    │ (export_utils.py)│
       │    └──────────────────┘
       │
┌──────▼──────────────────────────────┐
│  TensorFlow / Keras (MobileNetV2)   │
└─────────────────────────────────────┘
```

### AI Model

- **Architecture:** MobileNetV2 (Transfer Learning)
- **Framework:** TensorFlow 2.15 / Keras
- **Input Size:** 224x224 pixels
- **Output:** 25-class softmax
- **Preprocessing:** RGB normalization (0-1 range)

### Database

- **Engine:** SQLite
- **ORM:** SQLAlchemy
- **Schema:** Detection history with full metadata
- **Location:** `database/crop_diseases.db`

### Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| PyQt6 | 6.6.1 | GUI Framework |
| TensorFlow | 2.15.0 | Deep Learning |
| OpenCV | 4.9.0 | Image Processing |
| SQLAlchemy | 2.0.25 | Database ORM |
| ReportLab | 4.0.9 | PDF Generation |
| Pillow | 10.2.0 | Image Handling |
| NumPy | 1.24.3 | Numerical Computing |
| Pandas | 2.2.0 | Data Processing |

---

## 📁 Project Structure

```
ai-based-crop-disease-detector/
│
├── main.py                      # Application entry point
├── main_window.py               # Main window implementation
├── ui_components.py             # Reusable UI components
├── model.py                     # AI model and image processing
├── database.py                  # Database models and operations
├── export_utils.py              # PDF/CSV export functionality
├── config.py                    # Configuration settings
├── build.py                     # Build script for executable
│
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
├── README.md                    # This file
│
├── install_dependencies.bat     # Windows dependency installer
├── run.bat                      # Windows application launcher
│
├── models/                      # AI model storage
│   └── crop_disease_model.h5    # Trained model (auto-generated)
│
├── database/                    # Database files
│   └── crop_diseases.db         # SQLite database (auto-generated)
│
├── logs/                        # Application logs
│   └── app.log                  # Log file (auto-generated)
│
├── data/                        # Sample data (optional)
├── exports/                     # Exported reports (auto-generated)
└── temp/                        # Temporary files (auto-generated)
```

---

## 📸 Screenshots

### Main Detection Interface
```
┌─────────────────────────────────────────────────────────┐
│ 🌾 Crop Disease Detector              Version 1.0.0     │
├─────────────────────────────────────────────────────────┤
│  🔍 Detection │ 📊 History │ ℹ️ About                    │
├──────────────────────────┬──────────────────────────────┤
│                          │ Detection Result             │
│   [Image Upload Area]    │                              │
│   Drag & Drop Image Here │ Disease: Tomato Late Blight  │
│   or Click to Browse     │ Confidence: 95.32%           │
│                          │ [████████████████████] 95%   │
│                          │ Crop: Tomato                 │
│   🔍 Detect Disease      │ Severity: Critical           │
│   🗑️ Clear               │                              │
│                          │ Description: ...             │
│                          │ Treatment: ...               │
│                          │                              │
│                          │ Top 5 Predictions            │
│                          │ 1. Tomato Late Blight 95.32% │
│                          │ 2. Tomato Early Blight 3.21% │
│                          │ ...                          │
│                          │                              │
│                          │ 💾 Save    📄 Export PDF     │
└──────────────────────────┴──────────────────────────────┘
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

### Development Setup

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Coding Standards

- Follow PEP 8 style guide
- Add docstrings to all functions and classes
- Include type hints where appropriate
- Write unit tests for new features
- Update documentation as needed

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Plant disease dataset providers
- TensorFlow and Keras teams
- PyQt6 community
- All contributors and testers

---

## 📞 Support

For support, please:
- Open an issue on GitHub
- Check the documentation
- Review existing issues for solutions

---

## 🗺️ Roadmap

### Future Enhancements

- [ ] Support for additional crops (rice, wheat, cotton)
- [ ] Mobile app version (iOS/Android)
- [ ] Real-time camera feed detection
- [ ] Multi-language support
- [ ] Cloud-based model updates
- [ ] Batch processing for multiple images
- [ ] Integration with agricultural databases
- [ ] Disease progression tracking
- [ ] Treatment effectiveness analytics
- [ ] Community disease reporting

---

<div align="center">

**Made with ❤️ for farmers and agricultural researchers**

⭐ Star this repo if you find it helpful!

</div>
