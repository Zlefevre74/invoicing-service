from fastapi import FastAPI, Request
from starlette.responses import JSONResponse
from starlette import status

from adapters.inbound.schemas import ErrorResponse
from domain.errors import AlreadyExists, DomainError, InvalidInvoice, NotFound

STATUS_BY_ERROR: dict[type[DomainError], int] = {
    NotFound: status.HTTP_404_NOT_FOUND,
    AlreadyExists: status.HTTP_409_CONFLICT,
    InvalidInvoice: status.HTTP_422_UNPROCESSABLE_CONTENT,
}

async def domain_error_handler(request: Request, exception: DomainError) -> JSONResponse:
    return JSONResponse(
        status_code=STATUS_BY_ERROR.get(type(exception), status.HTTP_500_INTERNAL_SERVER_ERROR),
        content=ErrorResponse(detail=str(exception)).model_dump(),
    )

def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(DomainError, domain_error_handler)