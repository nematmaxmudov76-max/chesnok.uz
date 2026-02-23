from fastapi import status
from fastapi.requests import Request
from fastapi.responses import JSONResponse


class ToxirPcBroken(Exception):
    def __init__(self, msg: str):
        self.msg = msg


async def zero_division_error_exc(request: Request, exc: ZeroDivisionError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"message": exc.args[0]},
    )


async def toxir_pc_broken_exc(request: Request, exc: ToxirPcBroken):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"message": exc.msg},
    )
