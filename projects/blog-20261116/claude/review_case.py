"""Small review exercise: detect invalid port inputs and verify a fix."""


def parse_port(value):
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError("port must be a decimal integer")
    if isinstance(value, str) and (not value or not value.isascii() or not value.isdecimal()):
        raise ValueError("port must be a decimal integer")
    port = int(value)
    if not 1 <= port <= 65535:
        raise ValueError("port out of range")
    return port
