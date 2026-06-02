from fastapi import FastAPI

from app.api.routes import router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Agent Conversation Data Studio",
        version="0.1.0",
        description="Generate and validate multi-turn tool-calling conversations for LLM data work.",
    )
    app.include_router(router, prefix="/api/v1")
    return app


app = create_app()
