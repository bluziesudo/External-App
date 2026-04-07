from fastapi import FastAPI, Request
import nacl.signing
import nacl.exceptions
import os

app = FastAPI()

PUBLIC_KEY = "22eca27882552f6aef158678c46b5c38f79eb40344e71f0f0affef4ee1e6dcad"

def verify_signature(request: Request, body: bytes):
    signature = request.headers.get("X-Signature-Ed25519")
    timestamp = request.headers.get("X-Signature-Timestamp")

    verify_key = nacl.signing.VerifyKey(bytes.fromhex(PUBLIC_KEY))

    try:
        verify_key.verify(timestamp.encode() + body, bytes.fromhex(signature))
        return True
    except:
        return False

@app.post("/")
async def interactions(request: Request):
    body = await request.body()

    if not verify_signature(request, body):
        return {"error": "invalid request"}

    data = await request.json()

    # Discord ping
    if data["type"] == 1:
        return {"type": 1}

    # Slash commands
    if data["type"] == 2:
        name = data["data"]["name"]

        if name == "ping":
            return {
                "type": 4,
                "data": {
                    "content": "🏓 Pong!"
                }
            }

        if name == "say":
            return {
                "type": 4,
                "data": {
                    "content": "Hello from your Render bot 👋"
                }
            }

    return {}