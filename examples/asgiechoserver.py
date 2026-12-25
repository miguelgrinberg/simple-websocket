from collections.abc import Awaitable, Callable
from typing import Any
from simple_websocket import AioServer, ConnectionClosed


async def echo(
    scope: dict[str, Any],
    receive: Callable[[], Awaitable[dict[str, Any]]],
    send: Callable[[dict[str, Any]], Awaitable[None]],
) -> None:
    ws = await AioServer.accept(asgi=(scope, receive, send))
    try:
        while True:
            data = await ws.receive()
            if data is None or data == "close":
                await ws.close(reason=3000, message="Goodbye!")
                break
            await ws.send(data)
    except ConnectionClosed:
        pass
