from fastapi import Request
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.config import config


def get_client_ip(request: Request) -> str:
    if config.env == "prod":
        return request.headers.get("x-real-ip") or get_remote_address(request)

    return get_remote_address(request)


limiter = Limiter(key_func=get_client_ip)
