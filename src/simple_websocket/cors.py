def validate_origin(
    origin_header: str | None,
    host_header: str,
    allowed_origins: str | list[str] | None,
    forwarded_host: str | None = None,
    forwarded_proto: str | None = None,
) -> bool:
    if not origin_header:
        # if the client did not send an Origin header, then we assume it is not
        # a browser and we allow it
        return True
    if isinstance(allowed_origins, str):
        allowed_origins = [allowed_origins]
    if not allowed_origins:
        # if no specific origins are configured, we only allow the same origin
        url_scheme = origin_header.split(":")[0]
        if origin_header == f"{url_scheme}://{host_header}":
            return True
        elif forwarded_host:
            url_scheme = forwarded_proto or url_scheme
            return origin_header == f"{url_scheme}://{forwarded_host}"
    elif "*" in allowed_origins:
        # all origins are allowed
        return True
    else:
        # only explicitly configured origins are allowed
        return origin_header in allowed_origins
    return False
