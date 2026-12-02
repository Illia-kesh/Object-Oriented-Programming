"""Task 9.3: exception chaining with `raise ... from`."""
MIN_PORT, MAX_PORT = 1, 65535


class ConfigError(Exception):
    """The configuration is missing or invalid."""


def load_port(config):
    """Read and validate the 'port' value, chaining the root cause."""
    try:
        port = int(config["port"])
    except (KeyError, TypeError, ValueError) as error:
        raise ConfigError("cannot read 'port' from config") from error
    if not MIN_PORT <= port <= MAX_PORT:
        raise ConfigError(f"port {port} is out of range")
    return port
