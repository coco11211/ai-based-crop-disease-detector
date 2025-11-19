"""
UI Components for Crop Disease Detector
"""
from PyQt6.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
                              QTextEdit, QProgressBar, QTableWidget, QTableWidgetItem,
                              QHeaderView, QFrame, QScrollArea, QGroupBox)
from PyQt6.QtCore import Qt, pyqtSignal, QMimeData, QSize
from PyQt6.QtGui import QPixmap, QDragEnterEvent, QDropEvent, QFont, QColor, QPalette
import config


class ImageDropWidget(QLabel):
    """Widget for drag-and-drop image upload"""
    image_dropped = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setAcceptDrops(True)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet(f"""
            QLabel {{
                border: 3px dashed {config.THEME_COLOR};
                border-radius: 10px;
                background-color: #f5f5f5;
                min-height: 300px;
                padding: 20px;
            }}
            QLabel:hover {{
                background-color: #e8f5e9;
                border-color: {config.ACCENT_COLOR};
            }}
        """)

        self.default_text = "🖼️\n\nDrag & Drop Image Here\n\nor Click to Browse\n\nSupported: JPG, PNG, BMP, TIFF"
        self.setText(self.default_text)

        font = QFont()
        font.setPointSize(12)
        self.setFont(font)

        self.current_image_path = None
        self.setScaledContents(False)

    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.accept()
        else:
            event.ignore()

    def dropEvent(self, event: QDropEvent):
        files = [u.toLocalFile() for u in event.mimeData().urls()]
        if files:
            image_path = files[0]
            self.load_image(image_path)
            self.image_dropped.emit(image_path)

    def load_image(self, image_path):
        """Load and display image"""
        self.current_image_path = image_path
        pixmap = QPixmap(image_path)

        if not pixmap.isNull():
            # Scale pixmap to fit widget while maintaining aspect ratio
            scaled_pixmap = pixmap.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            self.setPixmap(scaled_pixmap)
        else:
            self.setText("❌ Failed to load image")

    def clear_image(self):
        """Clear the displayed image"""
        self.clear()
        self.setText(self.default_text)
        self.current_image_path = None

    def mousePressEvent(self, event):
        """Handle click to browse"""
        if event.button() == Qt.MouseButton.LeftButton:
            from PyQt6.QtWidgets import QFileDialog
            file_name, _ = QFileDialog.getOpenFileName(
                self,
                "Select Image",
                "",
                "Images (*.jpg *.jpeg *.png *.bmp *.tiff)"
            )
            if file_name:
                self.load_image(file_name)
                self.image_dropped.emit(file_name)


class ResultCard(QFrame):
    """Card widget for displaying detection results"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Setup the UI components"""
        self.setFrameStyle(QFrame.Shape.StyledPanel | QFrame.Shadow.Raised)
        self.setStyleSheet(f"""
            QFrame {{
                border: 2px solid {config.THEME_COLOR};
                border-radius: 10px;
                background-color: white;
                padding: 15px;
            }}
        """)

        layout = QVBoxLayout()

        # Title
        self.title_label = QLabel("Detection Result")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        self.title_label.setFont(title_font)
        layout.addWidget(self.title_label)

        # Disease name
        self.disease_label = QLabel("No detection yet")
        disease_font = QFont()
        disease_font.setPointSize(16)
        disease_font.setBold(True)
        self.disease_label.setFont(disease_font)
        self.disease_label.setStyleSheet(f"color: {config.THEME_COLOR};")
        layout.addWidget(self.disease_label)

        # Confidence
        self.confidence_label = QLabel("Confidence: --")
        conf_font = QFont()
        conf_font.setPointSize(12)
        self.confidence_label.setFont(conf_font)
        layout.addWidget(self.confidence_label)

        # Progress bar for confidence
        self.confidence_bar = QProgressBar()
        self.confidence_bar.setStyleSheet(f"""
            QProgressBar {{
                border: 2px solid grey;
                border-radius: 5px;
                text-align: center;
            }}
            QProgressBar::chunk {{
                background-color: {config.SUCCESS_COLOR};
            }}
        """)
        layout.addWidget(self.confidence_bar)

        # Crop type
        self.crop_label = QLabel("Crop: --")
        layout.addWidget(self.crop_label)

        # Severity
        self.severity_label = QLabel("Severity: --")
        layout.addWidget(self.severity_label)

        # Description
        desc_group = QGroupBox("Description")
        desc_layout = QVBoxLayout()
        self.description_text = QTextEdit()
        self.description_text.setReadOnly(True)
        self.description_text.setMaximumHeight(80)
        desc_layout.addWidget(self.description_text)
        desc_group.setLayout(desc_layout)
        layout.addWidget(desc_group)

        # Treatment
        treat_group = QGroupBox("Recommended Treatment")
        treat_layout = QVBoxLayout()
        self.treatment_text = QTextEdit()
        self.treatment_text.setReadOnly(True)
        self.treatment_text.setMaximumHeight(100)
        treat_layout.addWidget(self.treatment_text)
        treat_group.setLayout(treat_layout)
        layout.addWidget(treat_group)

        self.setLayout(layout)

    def display_result(self, result):
        """Display detection result"""
        # Disease name
        disease = result.get('disease', 'Unknown')
        self.disease_label.setText(disease.replace('___', ' - ').replace('_', ' '))

        # Confidence
        confidence = result.get('confidence', 0) * 100
        self.confidence_label.setText(f"Confidence: {confidence:.2f}%")
        self.confidence_bar.setValue(int(confidence))

        # Color based on confidence
        if confidence >= 80:
            color = config.SUCCESS_COLOR
        elif confidence >= 60:
            color = config.WARNING_COLOR
        else:
            color = config.ERROR_COLOR

        self.confidence_bar.setStyleSheet(f"""
            QProgressBar {{
                border: 2px solid grey;
                border-radius: 5px;
                text-align: center;
            }}
            QProgressBar::chunk {{
                background-color: {color};
            }}
        """)

        # Crop type
        crop_type = result.get('crop_type', 'Unknown')
        self.crop_label.setText(f"Crop: {crop_type}")

        # Severity
        severity = result.get('severity', 'Unknown')
        self.severity_label.setText(f"Severity: {severity}")

        severity_colors = {
            'None': config.SUCCESS_COLOR,
            'Low': config.SUCCESS_COLOR,
            'Low to Moderate': config.WARNING_COLOR,
            'Moderate': config.WARNING_COLOR,
            'High': config.ERROR_COLOR,
            'Critical': config.ERROR_COLOR
        }
        severity_color = severity_colors.get(severity, config.THEME_COLOR)
        self.severity_label.setStyleSheet(f"color: {severity_color}; font-weight: bold;")

        # Description
        description = result.get('description', 'No description available.')
        self.description_text.setPlainText(description)

        # Treatment
        treatment = result.get('treatment', 'No treatment information available.')
        self.treatment_text.setPlainText(treatment)

    def clear(self):
        """Clear the result display"""
        self.disease_label.setText("No detection yet")
        self.confidence_label.setText("Confidence: --")
        self.confidence_bar.setValue(0)
        self.crop_label.setText("Crop: --")
        self.severity_label.setText("Severity: --")
        self.description_text.clear()
        self.treatment_text.clear()


class Top5PredictionsWidget(QFrame):
    """Widget to display top 5 predictions"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Setup the UI"""
        self.setFrameStyle(QFrame.Shape.StyledPanel | QFrame.Shadow.Raised)
        self.setStyleSheet("""
            QFrame {
                border: 1px solid #ccc;
                border-radius: 5px;
                background-color: white;
                padding: 10px;
            }
        """)

        layout = QVBoxLayout()

        title = QLabel("Top 5 Predictions")
        title_font = QFont()
        title_font.setPointSize(12)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        self.table = QTableWidget()
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Disease", "Confidence"])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        layout.addWidget(self.table)
        self.setLayout(layout)

    def display_predictions(self, top5):
        """Display top 5 predictions"""
        self.table.setRowCount(len(top5))

        for i, pred in enumerate(top5):
            disease = pred['disease'].replace('___', ' - ').replace('_', ' ')
            confidence = f"{pred['confidence'] * 100:.2f}%"

            self.table.setItem(i, 0, QTableWidgetItem(disease))
            self.table.setItem(i, 1, QTableWidgetItem(confidence))

    def clear(self):
        """Clear the table"""
        self.table.setRowCount(0)


class StyledButton(QPushButton):
    """Styled button component"""

    def __init__(self, text, color=None, parent=None):
        super().__init__(text, parent)
        if color is None:
            color = config.THEME_COLOR

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
                min-width: 120px;
            }}
            QPushButton:hover {{
                background-color: {config.ACCENT_COLOR};
            }}
            QPushButton:pressed {{
                background-color: {config.THEME_COLOR};
            }}
            QPushButton:disabled {{
                background-color: #cccccc;
                color: #666666;
            }}
        """)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
