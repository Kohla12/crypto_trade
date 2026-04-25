from fastapi import FastAPI, WebSocket
import asyncio
import json

app = FastAPI()

@app.websocket("/ws/price")
async def ws(websocket: WebSocket):
    await websocket.accept()
    while True:
        await websocket.send_text(json.dumps({"price": 65000}))
        await asyncio.sleep(1)