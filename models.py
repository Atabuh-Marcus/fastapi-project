from datetime import datetime
from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
import uuid

class User(Base):
    __tablename__ = "users"
    id = Column(String(36),primary_key=True,default=lambda: str(uuid.uuid4()),index=True)
    name = Column(String(100), index=True)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255), nullable=False)
    tokens = relationship("Token",back_populates="user",cascade="all, delete-orphan")


class Token(Base):
    __tablename__ = "token"
    id = Column(String(36),primary_key=True,default=lambda: str(uuid.uuid4()),index=True)
    user_id = Column(String(36),ForeignKey("users.id", ondelete="CASCADE"),primary_key=True,index=True)
    access_token = Column(String, unique=True,nullable=False)
    refresh_token = Column(String, unique=True)
    created_at = Column(DateTime, default=datetime.now)
    expires_at = Column(DateTime, nullable=True)
    user = relationship("User",back_populates="tokens")