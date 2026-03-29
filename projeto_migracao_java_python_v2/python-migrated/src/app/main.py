from fastapi import FastAPI

from src.app.controllers.cliente_controller import router as cliente_router

app = FastAPI(title="Projeto Migrado de Java para Python")
app.include_router(cliente_router)


@app.get("/")
def healthcheck():
    return {"status": "ok", "mensagem": "API Python em execução"}
