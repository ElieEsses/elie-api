from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.auth.router import router as auth_router
from app.config import config
from app.projects.library.router import router as books_router
from app.projects.water.router import router as water_router
from app.shared.logging import setup_logging
from app.shared.rate_limit import limiter

setup_logging()

app = FastAPI(
    title="Elie's Project APIs",
    swagger_ui_parameters={
        "persistAuthorization": True if config.env == "dev" else False,
        "displayRequestDuration": True,
    },
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[config.frontend_url],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler,  # pyright: ignore[reportArgumentType]
)


@app.get("/health", tags=["Health"])
def root():
    return {"status": "healthy"}


app.include_router(auth_router)
app.include_router(books_router)
app.include_router(water_router)
