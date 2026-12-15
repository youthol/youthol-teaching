TIMEOUT = 30


def legacy_auth(token: str) -> bool:
    return token == "old-secret"
