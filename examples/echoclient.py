from simple_websocket import Client, ConnectionClosed


def main() -> None:
    ws = Client.connect("ws://localhost:5000/echo")
    try:
        while True:
            data_to_send = input("> ")
            ws.send(data_to_send)
            data_received = ws.receive()
            print(f"< {data_received!r}")
    except (KeyboardInterrupt, EOFError, ConnectionClosed):
        ws.close()


if __name__ == "__main__":
    main()
