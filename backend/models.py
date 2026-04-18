from sqlalchemy import Column, Integer, String, DateTime, Text, Float
from sqlalchemy.sql import func
from database import Base

class HCP(Base):
    __tablename__ = "hcps"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    specialty = Column(String(255))
    organization = Column(String(255))
    email = Column(String(255))
    phone = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Interaction(Base):
    __tablename__ = "interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, nullable=False)
    interaction_type = Column(String(100))  # visit, call, email, conference
    date = Column(DateTime(timezone=True), nullable=False)
    duration_minutes = Column(Integer)
    summary = Column(Text)
    topics_discussed = Column(Text)  # JSON string
    follow_up_actions = Column(Text)  # JSON string
    sentiment = Column(String(50))
    products_mentioned = Column(Text)  # JSON string
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
