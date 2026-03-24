from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base

class Camera(Base):
    __tablename__ = "cameras"

    id = Column(Integer, primary_key=True, index=True)
    camera_id = Column(String, index=True)
    train_id = Column(Integer, ForeignKey("trains.id"))