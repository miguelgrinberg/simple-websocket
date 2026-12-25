from aiohttp import web
from simple_websocket import AioServer, ConnectionClosed

app = web.Application()


async def echo(request: web.Request) -> web.Response:
    ws = await AioServer.accept(aiohttp=request)
    try:
        while True:
            data = await ws.receive()
            if data is None or data == "close":
                await ws.close(reason=3000, message="goodbye!")
                break
            await ws.send(data)
    except ConnectionClosed:
        pass
    return web.Response(text="")


app.add_routes(
    [
        web.get("/echo", echo),
        web.static("/", "./templates"),
    ]
)

if __name__ == "__main__":
    web.run_app(app, port=5000)
