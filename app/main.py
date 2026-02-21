from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, WebSocket
from .database import engine, Base
from .websocket_handler import handle_websocket
from .api_routes import router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
Base.metadata.create_all(bind=engine)

# REST API
app.include_router(router)

# WebSocket endpoint
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await handle_websocket(websocket)