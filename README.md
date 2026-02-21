# 🔐 Crypto Embedded IoT Gateway

Secure IoT Gateway with Hardware-Level AES Encryption (AES-128-CBC) and WebSocket Communication.

## 🚀 Features

- AES-128-CBC encryption
- Device Authentication (Device ID + API Key)
- Secure WebSocket communication
- SQLite database storage
- REST API endpoint
- Frontend monitoring dashboard

## 🏗 Architecture

Sensor → PIC → FPGA (AES-CBC Encrypt) → WebSocket → FastAPI Server → Database → Dashboard

## 📦 Installation

```bash
git clone <repo_url>
cd Crypto_IOT_gateway
python -m venv AES_env
AES_env\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app