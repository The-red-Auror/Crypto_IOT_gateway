import asyncio
import websockets
import base64
import json
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

AES_KEY = b'1234567890123456'
DEVICE_ID = "GATEWAY_01"
API_KEY = "SECRET123"



async def send_data():
    uri = "ws://127.0.0.1:8000/ws"

    async with websockets.connect(uri) as websocket:

        # Sensor payload
        payload = {
            "sensor": "Temp:30C",
            "anomaly_score": 0.22,
            "attack_detected": False
        }

        data = json.dumps(payload)
        padded_data = pad(data.encode(), 16)

        # Generate random IV
        iv = os.urandom(16)

        cipher = AES.new(AES_KEY, AES.MODE_CBC, iv)
        encrypted = cipher.encrypt(padded_data)

        packet = {
            "device_id": DEVICE_ID,
            "api_key": API_KEY,
            "iv": base64.b64encode(iv).decode(),
            "data": base64.b64encode(encrypted).decode()
        }

        print("Sending Secure Packet...")
        await websocket.send(json.dumps(packet))

        response = await websocket.recv()
        print("Server Response:", response)

asyncio.run(send_data())