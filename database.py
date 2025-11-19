"""
Database models and operations for Crop Disease Detector
"""
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import config

Base = declarative_base()

class DetectionHistory(Base):
    """Model for storing detection history"""
    __tablename__ = 'detection_history'

    id = Column(Integer, primary_key=True)
    image_path = Column(String(500), nullable=False)
    image_name = Column(String(255), nullable=False)
    detected_disease = Column(String(255), nullable=False)
    confidence = Column(Float, nullable=False)
    crop_type = Column(String(100))
    severity = Column(String(50))
    timestamp = Column(DateTime, default=datetime.now)
    notes = Column(Text)

    def __repr__(self):
        return f"<Detection(id={self.id}, disease={self.detected_disease}, confidence={self.confidence})>"


class Database:
    """Database management class"""

    def __init__(self, db_path=None):
        if db_path is None:
            db_path = config.DATABASE_PATH

        self.engine = create_engine(f'sqlite:///{db_path}')
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()

    def add_detection(self, image_path, image_name, disease, confidence, crop_type, severity, notes=""):
        """Add a new detection to the database"""
        detection = DetectionHistory(
            image_path=image_path,
            image_name=image_name,
            detected_disease=disease,
            confidence=confidence,
            crop_type=crop_type,
            severity=severity,
            notes=notes
        )
        self.session.add(detection)
        self.session.commit()
        return detection.id

    def get_all_detections(self):
        """Get all detections ordered by timestamp"""
        return self.session.query(DetectionHistory).order_by(
            DetectionHistory.timestamp.desc()
        ).all()

    def get_detection_by_id(self, detection_id):
        """Get a specific detection by ID"""
        return self.session.query(DetectionHistory).filter_by(id=detection_id).first()

    def delete_detection(self, detection_id):
        """Delete a detection by ID"""
        detection = self.get_detection_by_id(detection_id)
        if detection:
            self.session.delete(detection)
            self.session.commit()
            return True
        return False

    def get_statistics(self):
        """Get detection statistics"""
        total = self.session.query(DetectionHistory).count()

        # Get disease distribution
        from sqlalchemy import func
        disease_dist = self.session.query(
            DetectionHistory.detected_disease,
            func.count(DetectionHistory.id)
        ).group_by(DetectionHistory.detected_disease).all()

        # Get crop distribution
        crop_dist = self.session.query(
            DetectionHistory.crop_type,
            func.count(DetectionHistory.id)
        ).group_by(DetectionHistory.crop_type).all()

        return {
            'total': total,
            'disease_distribution': dict(disease_dist),
            'crop_distribution': dict(crop_dist)
        }

    def clear_all(self):
        """Clear all detection history"""
        self.session.query(DetectionHistory).delete()
        self.session.commit()

    def close(self):
        """Close database connection"""
        self.session.close()
