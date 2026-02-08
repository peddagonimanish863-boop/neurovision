from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
import uvicorn
from datetime import datetime

from app.core.config import settings
from app.core.database import engine, Base
from app.models import User, Device, CalibrationProfile, EEGSession, IntentLog, UserFeedback, AnalyticsEvent
from app.api.v1 import auth, users, eeg, intents, calibration, analytics

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="BCI-AR-AI Integration Platform",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Compression
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Include routers
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["Authentication"])
app.include_router(users.router, prefix=f"{settings.API_V1_STR}/users", tags=["Users"])
app.include_router(eeg.router, prefix=f"{settings.API_V1_STR}/eeg", tags=["EEG Data"])
app.include_router(intents.router, prefix=f"{settings.API_V1_STR}/intents", tags=["Intents"])
app.include_router(calibration.router, prefix=f"{settings.API_V1_STR}/calibration", tags=["Calibration"])
app.include_router(analytics.router, prefix=f"{settings.API_V1_STR}/analytics", tags=["Analytics"])

# Connection manager for WebSockets
class ConnectionManager:
    def __init__(self):
        self.active_connections: list = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                pass

manager = ConnectionManager()

@app.get("/")
async def root():
    return {
        "message": "NeuroVision API",
        "version": "1.0.0",
        "docs": "/api/docs",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "database": "connected",
        "ml_service": "ready"
    }

# WebSocket endpoint for real-time EEG streaming
@app.websocket("/ws/eeg/{user_id}")
async def websocket_eeg_stream(websocket: WebSocket, user_id: str):
    await manager.connect(websocket)
    try:
        while True:
            # Receive EEG data from client
            data = await websocket.receive_json()
            
            # Process EEG data
            from app.services.ml_inference import process_eeg_stream
            result = await process_eeg_stream(data, user_id)
            
            # Send inference result back
            await websocket.send_json(result)
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        print(f"WebSocket error: {e}")
        manager.disconnect(websocket)

@app.on_event("startup")
async def startup_event():
    """Initialize ML models on startup"""
    from app.services.ml_inference import classifier
    print("ML models initialized")

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
