from fastapi import Request

from slowapi import Limiter
from slowapi.util import get_remote_address


def get_client_ip(request: Request) -> str:
    return "global_rate_limit"


limiter = Limiter(key_func=get_client_ip)
