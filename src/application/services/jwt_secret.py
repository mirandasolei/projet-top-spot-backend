import os


def get_jwt_secret() -> str:
    secret = os.environ.get("JWT_SECRET")

    if not secret:
        raise RuntimeError("JWT_SECRET is not defined")

    return secret
