from fastapi import WebSocket
from .crypto_utils import decrypt_data
from .database import SessionLocal
from .models import SensorData
import json

VALID_DEVICES = {
    "GATEWAY_01": "SECRET123"
}

async def handle_websocket(websocket: WebSocket):
    await websocket.accept()
    print("Gateway Connected")

    while True:
        try:
            message = await websocket.receive_text()
            print("Received Raw:", message)

            packet = json.loads(message)

            device_id = packet.get("device_id")
            api_key = packet.get("api_key")

            if VALID_DEVICES.get(device_id) != api_key:
                print("Authentication Failed")
                await websocket.send_text("Authentication Failed")
                continue

            decrypted = decrypt_data(packet["iv"], packet["data"])
            print("Decrypted:", decrypted)

            data = json.loads(decrypted)

            await websocket.send_text("Secure Data Stored")

        except Exception as e:
            print("ERROR OCCURRED:", e)
            break