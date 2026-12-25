import asyncio
from simple_websocket import AioClient, ConnectionClosed


async def main() -> None:
    ws = await AioClient.connect("ws://localhost:5000/echo")
    try:
        while True:
            data_to_send = input("> ")
            await ws.send(data_to_send)
            data_received = await ws.receive()
            print(f"< {data_received!r}")
    except (KeyboardInterrupt, EOFError, ConnectionClosed):
        await ws.close()


if __name__ == "__main__":
    asyncio.run(main())
