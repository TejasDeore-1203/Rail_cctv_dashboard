from fastapi import FastAPI
from app.db.database import Base, engine
from app.routes import video, dashboard
from app.utils.exceptions import global_exception_handler
from app.auth import auth_routes


app = FastAPI(title="Railway CCTV Monitoring API")


Base.metadata.create_all(bind=engine)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(video.router)
app.include_router(dashboard.router)
app.include_router(auth_routes.router)


app.add_exception_handler(Exception, global_exception_handler)

@app.get("/")
def root():
    return {"message": "API is running"}