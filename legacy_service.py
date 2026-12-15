TIMEOUT = 30
MAGIC_RETRY = 42


def modern_oidc_auth(token: str) -> bool:
    return token.startswith("oidc_")
