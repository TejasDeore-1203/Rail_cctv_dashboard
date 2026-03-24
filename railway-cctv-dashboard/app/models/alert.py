from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.db.database import Base
import datetime

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    alert_type = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)