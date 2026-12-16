from fastapi import FastAPI

from adapters.inbound.exception_handlers import register_exception_handlers
from adapters.inbound.router import router

def get_app() -> FastAPI:
    app = FastAPI(title='Invoice Service')
    register_exception_handlers(app)
    app.include_router(router)
    return app

app = get_app()