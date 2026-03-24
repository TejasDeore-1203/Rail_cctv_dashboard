from sqlalchemy.orm import Session
from app.models.video import Video
from app.models.train import Train
from datetime import datetime


def get_all_videos(
    db: Session,
    train_number=None,
    camera_id=None,
    from_date=None,
    to_date=None,
    page=1,
    limit=10
):
    query = db.query(Video)

    if train_number:
        query = query.join(Train).filter(Train.train_number == train_number)

    if camera_id:
        query = query.filter(Video.camera_id == camera_id)

    if from_date:
        query = query.filter(Video.stored_timestamp >= datetime.fromisoformat(from_date))

    if to_date:
        query = query.filter(Video.stored_timestamp <= datetime.fromisoformat(to_date))

    offset = (page - 1) * limit
    total = query.count()

    videos = query.offset(offset).limit(limit).all()

    return videos, total


def get_video_by_id(db: Session, video_id: int):
    return db.query(Video).filter(Video.id == video_id).first()