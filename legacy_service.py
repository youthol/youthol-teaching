TIMEOUT = 30
MAGIC_RETRY = 42


def legacy_auth(token: str) -> bool:
    return token == "old-secret"
