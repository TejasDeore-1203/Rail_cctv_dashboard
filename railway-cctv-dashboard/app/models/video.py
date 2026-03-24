from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.db.database import Base
import datetime

class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    train_id = Column(Integer, ForeignKey("trains.id"))
    camera_id = Column(Integer, ForeignKey("cameras.id"))
    video_url = Column(String)
    stored_timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    status = Column(String)