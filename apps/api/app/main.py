from fastapi import FastAPI

from app.api.routes import annotations, data_tasks, diagnosis, health, market, rules, watchlist


def create_app() -> FastAPI:
    app = FastAPI(title="Codex Mind Stock Platform", version="0.1.0")

    app.include_router(health.router)
    app.include_router(data_tasks.router, prefix="/data-tasks", tags=["data-tasks"])
    app.include_router(market.router, prefix="/market", tags=["market"])
    app.include_router(rules.router, prefix="/rules", tags=["rules"])
    app.include_router(diagnosis.router, prefix="/diagnosis", tags=["diagnosis"])
    app.include_router(annotations.router, prefix="/annotations", tags=["annotations"])
    app.include_router(watchlist.router, prefix="/watchlist", tags=["watchlist"])

    return app


app = create_app()

