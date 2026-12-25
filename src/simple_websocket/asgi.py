import asyncio
from collections.abc import Awaitable, Callable  # pragma: no cover
from typing import Any  # pragma: no cover
from .aiows import AioServer
from .errors import ConnectionClosed  # pragma: no cover


class WebSocketASGI(AioServer):  # pragma: no cover
    def __init__(
        self,
        scope: dict[str, Any],
        receive: Callable[[], Awaitable[dict[str, Any]]],
        send: Callable[[dict[str, Any]], Awaitable[None]],
        subprotocols: list[str] | None = None,
    ):
        self._scope = scope
        self._receive = receive
        self._send = send
        self.subprotocols = subprotocols or []
        self.subprotocol = None
        self.connected = False

    @classmethod
    async def accept(  # type: ignore[override]
        cls,
        scope: dict[str, Any],
        receive: Callable[[], Awaitable[dict[str, Any]]],
        send: Callable[[dict[str, Any]], Awaitable[None]],
        subprotocols: list[str] | None = None,
    ) -> AioServer:
        ws = WebSocketASGI(scope, receive, send, subprotocols=subprotocols)
        await ws._accept()
        return ws

    async def _accept(self) -> None:
        connect = await self._receive()
        if connect["type"] != "websocket.connect":
            raise ValueError("Expected websocket.connect")
        for subprotocol in self._scope["subprotocols"]:
            if subprotocol in self.subprotocols:
                self.subprotocol = subprotocol
                break
        await self._send({"type": "websocket.accept", "subprotocol": self.subprotocol})
        self.connected = True

    async def receive(self, timeout: float | int | None = None) -> str | bytes | None:
        try:
            message = await asyncio.wait_for(self._receive(), timeout)
        except TimeoutError:
            return None
        if message["type"] == "websocket.disconnect":
            raise ConnectionClosed()
        elif message["type"] != "websocket.receive":
            raise OSError(32, "Websocket message type not supported")
        return message.get("text", message.get("bytes"))

    async def send(self, data: str | bytes) -> None:
        if isinstance(data, str):
            await self._send({"type": "websocket.send", "text": data})
        else:
            await self._send({"type": "websocket.send", "bytes": data})

    async def close(
        self, reason: int | None = None, message: str | None = None
    ) -> None:
        if self.connected:
            try:
                await self._send(
                    {"type": "websocket.close", "code": reason, "reason": message}
                )
            except Exception:
                pass
            self.connected = False
