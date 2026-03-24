from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.video import Video
from fastapi.encoders import jsonable_encoder

router = APIRouter()


@router.get("/api/videos")
def get_videos(db: Session = Depends(get_db)):
    videos = db.query(Video).all()

    return {
        "success": True,
        "message": "Videos fetched successfully",
        "data": jsonable_encoder(videos) 
    }