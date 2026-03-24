from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.video import Video
from app.models.alert import Alert

router = APIRouter()

@router.get("/api/dashboard/summary")
def dashboard_summary(db: Session = Depends(get_db)):
    total_videos = db.query(Video).count()
    total_alerts = db.query(Alert).count()

    return {
        "success": True,
        "data": {
            "total_videos_today": total_videos,
            "alerts": total_alerts,
            "storage_usage": "2GB"
        }
    }