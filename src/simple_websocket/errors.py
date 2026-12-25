from wsproto.frame_protocol import CloseReason


class SimpleWebsocketError(RuntimeError):
    pass


class ConnectionError(SimpleWebsocketError):
    """Connection error exception class."""

    def __init__(self, status_code: int | None = None):  # pragma: no cover
        self.status_code = status_code
        super().__init__(f"Connection error: {status_code}")


class ConnectionClosed(SimpleWebsocketError):
    """Connection closed exception class."""

    def __init__(
        self,
        reason: CloseReason = CloseReason.NO_STATUS_RCVD,
        message: str | None = None,
    ):
        self.reason = reason
        self.message = message
        super().__init__(f'Connection closed: {reason} {message or ""}')


class OriginNotAllowed(SimpleWebsocketError):
    """The origin for the connection is not allowed."""

    def __init__(self, origin: str):
        self.origin = origin
        super().__init__(f"Origin not allowed: {origin}")
