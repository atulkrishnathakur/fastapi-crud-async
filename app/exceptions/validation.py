from fastapi import HTTPException, Response, Request
from fastapi.responses import JSONResponse

class CustomeAPIException(Exception):
    def __init__(self, status_code: int | None = 422, status: bool|None = False, message: str | None = None, data: list = None):
        self.status_code = status_code
        self.status = status
        self.message = message
        self.data = data

async def custom_api_exception_handler(request: Request, exc: CustomeAPIException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status_code": exc.status_code,
            "status": exc.status,
            "message": exc.message,
            "data": exc.data
        }
    ) 