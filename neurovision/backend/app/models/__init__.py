from sqlalchemy import Column, String, Boolean, DateTime, JSONB, Float, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255))
    avatar_url = Column(String(512))
    
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    role = Column(String(50), default="user")  # user, researcher, admin
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime)
    
    # Relationships
    devices = relationship("Device", back_populates="user", cascade="all, delete-orphan")
    calibration_profiles = relationship("CalibrationProfile", back_populates="user", cascade="all, delete-orphan")
    eeg_sessions = relationship("EEGSession", back_populates="user", cascade="all, delete-orphan")
    intent_logs = relationship("IntentLog", back_populates="user", cascade="all, delete-orphan")
    feedback = relationship("UserFeedback", back_populates="user", cascade="all, delete-orphan")
    analytics_events = relationship("AnalyticsEvent", back_populates="user", cascade="all, delete-orphan")

class Device(Base):
    __tablename__ = "devices"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    
    device_type = Column(String(50))  # bci_headband, ar_glasses, edge_unit
    serial_number = Column(String(100), unique=True, nullable=False)
    firmware_version = Column(String(50))
    hardware_version = Column(String(50))
    
    last_sync = Column(DateTime)
    battery_level = Column(Integer)
    is_active = Column(Boolean, default=True)
    
    metadata = Column(JSONB, default={})
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    user = relationship("User", back_populates="devices")

class CalibrationProfile(Base):
    __tablename__ = "calibration_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id"))
    
    version = Column(Integer, default=1)
    accuracy = Column(Float)
    num_samples = Column(Integer)
    
    intents = Column(JSONB)  # List of intents calibrated
    model_path = Column(String(512))  # S3/MinIO path
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    expires_at = Column(DateTime)
    
    user = relationship("User", back_populates="calibration_profiles")

class EEGSession(Base):
    __tablename__ = "eeg_sessions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id"))
    calibration_profile_id = Column(UUID(as_uuid=True), ForeignKey("calibration_profiles.id"))
    
    session_type = Column(String(50))  # calibration, live, testing
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime)
    
    duration_seconds = Column(Integer)
    num_samples = Column(Integer)
    quality_score = Column(Float)
    
    metadata = Column(JSONB, default={})
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    user = relationship("User", back_populates="eeg_sessions")

class IntentLog(Base):
    __tablename__ = "intent_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    session_id = Column(UUID(as_uuid=True), ForeignKey("eeg_sessions.id"))
    
    predicted_intent = Column(String(100))
    confidence = Column(Float)
    context = Column(JSONB)  # Visual context, location, etc.
    action_taken = Column(String(100))  # executed, confirmed, dismissed
    
    latency_ms = Column(Integer)
    was_correct = Column(Boolean)
    actual_intent = Column(String(100))
    
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    
    user = relationship("User", back_populates="intent_logs")

class UserFeedback(Base):
    __tablename__ = "user_feedback"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    intent_log_id = Column(UUID(as_uuid=True), ForeignKey("intent_logs.id"))
    
    feedback_type = Column(String(50))  # correction, rating, comment
    actual_intent = Column(String(100))
    rating = Column(Integer)  # 1-5
    comment = Column(String(1024))
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    user = relationship("User", back_populates="feedback")

class AnalyticsEvent(Base):
    __tablename__ = "analytics_events"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    event_type = Column(String(100))  # page_view, feature_used, error, etc.
    event_data = Column(JSONB)
    
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    
    user = relationship("User", back_populates="analytics_events")
