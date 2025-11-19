"""
Main Window for Crop Disease Detector Application
"""
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                              QTabWidget, QMessageBox, QFileDialog, QLabel,
                              QTableWidget, QTableWidgetItem, QHeaderView,
                              QPushButton, QDialog, QTextEdit, QSplitter,
                              QStatusBar, QMenuBar, QMenu)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QSize
from PyQt6.QtGui import QAction, QIcon, QPixmap, QFont
import config
import logging
from pathlib import Path
from datetime import datetime
from ui_components import (ImageDropWidget, ResultCard, Top5PredictionsWidget,
                           StyledButton)
from model import CropDiseaseModel
from database import Database
from export_utils import ExportManager

logger = logging.getLogger(__name__)


class PredictionThread(QThread):
    """Thread for running predictions without blocking UI"""
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)

    def __init__(self, model, image_path):
        super().__init__()
        self.model = model
        self.image_path = image_path

    def run(self):
        try:
            result = self.model.predict(self.image_path)
            self.finished.emit(result)
        except Exception as e:
            self.error.emit(str(e))


class MainWindow(QMainWindow):
    """Main application window"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{config.APP_NAME} v{config.APP_VERSION}")
        self.setGeometry(100, 100, config.WINDOW_WIDTH, config.WINDOW_HEIGHT)

        # Initialize components
        self.model = None
        self.database = Database()
        self.export_manager = ExportManager()
        self.current_image_path = None
        self.current_result = None
        self.prediction_thread = None

        # Setup UI
        self.setup_ui()
        self.setup_menubar()
        self.setup_statusbar()

        # Load model
        self.load_model()

        logger.info("Application started")

    def setup_ui(self):
        """Setup the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QVBoxLayout()

        # Header
        header = self.create_header()
        main_layout.addWidget(header)

        # Tab widget
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #cccccc;
                border-radius: 5px;
            }
            QTabBar::tab {
                background-color: #f0f0f0;
                padding: 10px 20px;
                margin: 2px;
                border-radius: 5px 5px 0 0;
            }
            QTabBar::tab:selected {
                background-color: #2E7D32;
                color: white;
                font-weight: bold;
            }
        """)

        # Detection tab
        detection_tab = self.create_detection_tab()
        self.tabs.addTab(detection_tab, "🔍 Detection")

        # History tab
        history_tab = self.create_history_tab()
        self.tabs.addTab(history_tab, "📊 History")

        # About tab
        about_tab = self.create_about_tab()
        self.tabs.addTab(about_tab, "ℹ️ About")

        main_layout.addWidget(self.tabs)

        central_widget.setLayout(main_layout)

    def create_header(self):
        """Create application header"""
        header = QWidget()
        header.setStyleSheet(f"""
            QWidget {{
                background-color: {config.THEME_COLOR};
                border-radius: 5px;
                padding: 15px;
            }}
        """)

        layout = QHBoxLayout()

        title = QLabel(f"🌾 {config.APP_NAME}")
        title.setStyleSheet("color: white; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)

        layout.addStretch()

        version = QLabel(f"Version {config.APP_VERSION}")
        version.setStyleSheet("color: white; font-size: 12px;")
        layout.addWidget(version)

        header.setLayout(layout)
        return header

    def create_detection_tab(self):
        """Create the main detection tab"""
        tab = QWidget()
        layout = QHBoxLayout()

        # Left side - Image upload
        left_widget = QWidget()
        left_layout = QVBoxLayout()

        # Image drop widget
        self.image_widget = ImageDropWidget()
        self.image_widget.image_dropped.connect(self.on_image_loaded)
        left_layout.addWidget(self.image_widget)

        # Buttons
        button_layout = QHBoxLayout()

        self.detect_button = StyledButton("🔍 Detect Disease")
        self.detect_button.clicked.connect(self.detect_disease)
        self.detect_button.setEnabled(False)
        button_layout.addWidget(self.detect_button)

        self.clear_button = StyledButton("🗑️ Clear", "#757575")
        self.clear_button.clicked.connect(self.clear_all)
        button_layout.addWidget(self.clear_button)

        left_layout.addLayout(button_layout)
        left_widget.setLayout(left_layout)

        # Right side - Results
        right_widget = QWidget()
        right_layout = QVBoxLayout()

        # Result card
        self.result_card = ResultCard()
        right_layout.addWidget(self.result_card)

        # Top 5 predictions
        self.top5_widget = Top5PredictionsWidget()
        right_layout.addWidget(self.top5_widget)

        # Action buttons
        action_layout = QHBoxLayout()

        self.save_button = StyledButton("💾 Save Result")
        self.save_button.clicked.connect(self.save_result)
        self.save_button.setEnabled(False)
        action_layout.addWidget(self.save_button)

        self.export_button = StyledButton("📄 Export PDF")
        self.export_button.clicked.connect(self.export_result)
        self.export_button.setEnabled(False)
        action_layout.addWidget(self.export_button)

        right_layout.addLayout(action_layout)
        right_widget.setLayout(right_layout)

        # Add to splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)

        layout.addWidget(splitter)
        tab.setLayout(layout)
        return tab

    def create_history_tab(self):
        """Create history tab"""
        tab = QWidget()
        layout = QVBoxLayout()

        # Title
        title = QLabel("Detection History")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(title)

        # Table
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(6)
        self.history_table.setHorizontalHeaderLabels([
            "ID", "Date & Time", "Disease", "Confidence", "Crop", "Severity"
        ])
        self.history_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.history_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.history_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.history_table.doubleClicked.connect(self.view_history_details)

        layout.addWidget(self.history_table)

        # Buttons
        button_layout = QHBoxLayout()

        refresh_btn = StyledButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_history)
        button_layout.addWidget(refresh_btn)

        export_history_btn = StyledButton("📊 Export History")
        export_history_btn.clicked.connect(self.export_history)
        button_layout.addWidget(export_history_btn)

        clear_history_btn = StyledButton("🗑️ Clear All", config.ERROR_COLOR)
        clear_history_btn.clicked.connect(self.clear_history)
        button_layout.addWidget(clear_history_btn)

        button_layout.addStretch()

        layout.addLayout(button_layout)
        tab.setLayout(layout)
        return tab

    def create_about_tab(self):
        """Create about tab"""
        tab = QWidget()
        layout = QVBoxLayout()

        about_text = QTextEdit()
        about_text.setReadOnly(True)
        about_text.setHtml(f"""
        <h1 style="color: {config.THEME_COLOR};">🌾 {config.APP_NAME}</h1>
        <h3>Version {config.APP_VERSION}</h3>

        <p><b>An AI-powered desktop application for detecting crop diseases from images.</b></p>

        <h3>Features:</h3>
        <ul>
            <li>✅ Supports 25 different crop diseases across multiple crops</li>
            <li>✅ Real-time disease detection using deep learning</li>
            <li>✅ Detailed disease information and treatment recommendations</li>
            <li>✅ Detection history tracking</li>
            <li>✅ Export results to PDF and CSV</li>
            <li>✅ User-friendly drag-and-drop interface</li>
        </ul>

        <h3>Supported Crops:</h3>
        <ul>
            <li>🍎 Apple</li>
            <li>🌽 Corn (Maize)</li>
            <li>🍇 Grape</li>
            <li>🥔 Potato</li>
            <li>🍅 Tomato</li>
        </ul>

        <h3>How to Use:</h3>
        <ol>
            <li>Go to the "Detection" tab</li>
            <li>Drag and drop an image or click to browse</li>
            <li>Click "Detect Disease" button</li>
            <li>View results with confidence scores and treatment recommendations</li>
            <li>Save results to history or export as PDF</li>
        </ol>

        <h3>Technical Details:</h3>
        <ul>
            <li>Model: MobileNetV2-based CNN</li>
            <li>Framework: TensorFlow/Keras</li>
            <li>UI: PyQt6</li>
            <li>Database: SQLite</li>
        </ul>

        <p><i>Developed by {config.APP_AUTHOR}</i></p>
        <p><i>© 2024 All Rights Reserved</i></p>
        """)

        layout.addWidget(about_text)
        tab.setLayout(layout)
        return tab

    def setup_menubar(self):
        """Setup menu bar"""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("&File")

        open_action = QAction("&Open Image", self)
        open_action.triggered.connect(self.open_image)
        file_menu.addAction(open_action)

        file_menu.addSeparator()

        exit_action = QAction("E&xit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # View menu
        view_menu = menubar.addMenu("&View")

        history_action = QAction("&History", self)
        history_action.triggered.connect(lambda: self.tabs.setCurrentIndex(1))
        view_menu.addAction(history_action)

        # Help menu
        help_menu = menubar.addMenu("&Help")

        about_action = QAction("&About", self)
        about_action.triggered.connect(lambda: self.tabs.setCurrentIndex(2))
        help_menu.addAction(about_action)

    def setup_statusbar(self):
        """Setup status bar"""
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        self.statusbar.showMessage("Ready")

    def load_model(self):
        """Load AI model"""
        try:
            self.statusbar.showMessage("Loading AI model...")
            self.model = CropDiseaseModel()
            self.statusbar.showMessage("Model loaded successfully", 3000)
            logger.info("Model loaded successfully")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            QMessageBox.critical(self, "Error", f"Failed to load model: {e}")
            self.statusbar.showMessage("Error loading model", 3000)

    def on_image_loaded(self, image_path):
        """Handle image loaded event"""
        self.current_image_path = image_path
        self.detect_button.setEnabled(True)
        self.statusbar.showMessage(f"Image loaded: {Path(image_path).name}")
        logger.info(f"Image loaded: {image_path}")

    def detect_disease(self):
        """Run disease detection"""
        if not self.current_image_path or not self.model:
            return

        self.detect_button.setEnabled(False)
        self.statusbar.showMessage("Analyzing image...")

        # Run prediction in separate thread
        self.prediction_thread = PredictionThread(self.model, self.current_image_path)
        self.prediction_thread.finished.connect(self.on_prediction_complete)
        self.prediction_thread.error.connect(self.on_prediction_error)
        self.prediction_thread.start()

    def on_prediction_complete(self, result):
        """Handle prediction completion"""
        self.current_result = result
        self.result_card.display_result(result)

        if 'top5' in result:
            self.top5_widget.display_predictions(result['top5'])

        self.detect_button.setEnabled(True)
        self.save_button.setEnabled(True)
        self.export_button.setEnabled(True)

        disease = result.get('disease', 'Unknown')
        confidence = result.get('confidence', 0) * 100

        self.statusbar.showMessage(
            f"Detection complete: {disease} ({confidence:.1f}% confidence)",
            5000
        )

        logger.info(f"Detection complete: {disease} with {confidence:.1f}% confidence")

    def on_prediction_error(self, error_msg):
        """Handle prediction error"""
        QMessageBox.critical(self, "Prediction Error", f"Error during detection:\n{error_msg}")
        self.detect_button.setEnabled(True)
        self.statusbar.showMessage("Detection failed", 3000)
        logger.error(f"Prediction error: {error_msg}")

    def save_result(self):
        """Save result to database"""
        if not self.current_result or not self.current_image_path:
            return

        try:
            self.database.add_detection(
                image_path=self.current_image_path,
                image_name=Path(self.current_image_path).name,
                disease=self.current_result['disease'],
                confidence=self.current_result['confidence'],
                crop_type=self.current_result['crop_type'],
                severity=self.current_result.get('severity', 'Unknown')
            )

            QMessageBox.information(self, "Success", "Result saved to history!")
            self.statusbar.showMessage("Result saved", 3000)
            self.load_history()
            logger.info("Result saved to database")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save result:\n{e}")
            logger.error(f"Error saving result: {e}")

    def export_result(self):
        """Export current result to PDF"""
        if not self.current_result or not self.current_image_path:
            return

        try:
            file_name, _ = QFileDialog.getSaveFileName(
                self,
                "Export PDF",
                f"detection_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                "PDF Files (*.pdf)"
            )

            if file_name:
                self.export_manager.export_single_detection_pdf(
                    file_name,
                    self.current_image_path,
                    self.current_result
                )
                QMessageBox.information(self, "Success", f"Report exported to:\n{file_name}")
                self.statusbar.showMessage("Report exported", 3000)
                logger.info(f"Report exported to {file_name}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to export report:\n{e}")
            logger.error(f"Error exporting report: {e}")

    def clear_all(self):
        """Clear all inputs and results"""
        self.image_widget.clear_image()
        self.result_card.clear()
        self.top5_widget.clear()
        self.current_image_path = None
        self.current_result = None
        self.detect_button.setEnabled(False)
        self.save_button.setEnabled(False)
        self.export_button.setEnabled(False)
        self.statusbar.showMessage("Cleared", 2000)

    def open_image(self):
        """Open image file dialog"""
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Open Image",
            "",
            "Images (*.jpg *.jpeg *.png *.bmp *.tiff)"
        )
        if file_name:
            self.image_widget.load_image(file_name)
            self.on_image_loaded(file_name)

    def load_history(self):
        """Load detection history"""
        try:
            detections = self.database.get_all_detections()
            self.history_table.setRowCount(len(detections))

            for i, detection in enumerate(detections):
                self.history_table.setItem(i, 0, QTableWidgetItem(str(detection.id)))
                self.history_table.setItem(i, 1, QTableWidgetItem(
                    detection.timestamp.strftime('%Y-%m-%d %H:%M:%S')
                ))
                self.history_table.setItem(i, 2, QTableWidgetItem(
                    detection.detected_disease.replace('___', ' - ').replace('_', ' ')
                ))
                self.history_table.setItem(i, 3, QTableWidgetItem(
                    f"{detection.confidence * 100:.2f}%"
                ))
                self.history_table.setItem(i, 4, QTableWidgetItem(detection.crop_type))
                self.history_table.setItem(i, 5, QTableWidgetItem(detection.severity))

            self.statusbar.showMessage(f"Loaded {len(detections)} history records", 3000)

        except Exception as e:
            logger.error(f"Error loading history: {e}")
            QMessageBox.critical(self, "Error", f"Failed to load history:\n{e}")

    def view_history_details(self, index):
        """View details of a history record"""
        row = index.row()
        detection_id = int(self.history_table.item(row, 0).text())

        detection = self.database.get_detection_by_id(detection_id)
        if detection:
            dialog = QMessageBox(self)
            dialog.setWindowTitle("Detection Details")
            dialog.setText(f"""
            <b>Detection ID:</b> {detection.id}<br>
            <b>Date:</b> {detection.timestamp.strftime('%Y-%m-%d %H:%M:%S')}<br>
            <b>Image:</b> {detection.image_name}<br>
            <b>Disease:</b> {detection.detected_disease.replace('___', ' - ').replace('_', ' ')}<br>
            <b>Confidence:</b> {detection.confidence * 100:.2f}%<br>
            <b>Crop:</b> {detection.crop_type}<br>
            <b>Severity:</b> {detection.severity}
            """)
            dialog.exec()

    def export_history(self):
        """Export history to CSV"""
        try:
            file_name, _ = QFileDialog.getSaveFileName(
                self,
                "Export History",
                f"detection_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                "CSV Files (*.csv)"
            )

            if file_name:
                detections = self.database.get_all_detections()
                self.export_manager.export_history_csv(file_name, detections)
                QMessageBox.information(self, "Success", f"History exported to:\n{file_name}")
                logger.info(f"History exported to {file_name}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to export history:\n{e}")
            logger.error(f"Error exporting history: {e}")

    def clear_history(self):
        """Clear all history"""
        reply = QMessageBox.question(
            self,
            "Confirm Clear",
            "Are you sure you want to clear all detection history?\nThis action cannot be undone.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            try:
                self.database.clear_all()
                self.load_history()
                QMessageBox.information(self, "Success", "History cleared!")
                logger.info("History cleared")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to clear history:\n{e}")
                logger.error(f"Error clearing history: {e}")

    def closeEvent(self, event):
        """Handle application close"""
        self.database.close()
        logger.info("Application closed")
        event.accept()
