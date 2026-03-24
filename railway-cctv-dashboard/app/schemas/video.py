from pydantic import BaseModel
from datetime import datetime

class VideoResponse(BaseModel):
    id: int
    train_id: int
    camera_id: int
    video_url: str
    stored_timestamp: datetime
    status: str

    class Config:
        from_attributes = True