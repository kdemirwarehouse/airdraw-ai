"""Smoke test: the installed server libraries can exchange WebSocket JSON.

It uses a throwaway app because the real server does not exist yet.
"""

from fastapi import FastAPI, WebSocket
from fastapi.testclient import TestClient


def test_websocket_json_round_trip() -> None:
    app = FastAPI()

    @app.websocket("/echo")
    async def echo(websocket: WebSocket) -> None:
        await websocket.accept()
        await websocket.send_json(await websocket.receive_json())
        await websocket.close()

    message = {"type": "frame", "seq": 1, "x": 0.5, "y": 0.25}
    with TestClient(app).websocket_connect("/echo") as socket:
        socket.send_json(message)
        assert socket.receive_json() == message
