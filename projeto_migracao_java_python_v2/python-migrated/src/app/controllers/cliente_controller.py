from fastapi import APIRouter, HTTPException

from src.app.exceptions.app_exceptions import BusinessException
from src.app.schemas.cliente_schema import ClienteCreate
from src.app.services.cliente_service import ClienteService

router = APIRouter(prefix="/clientes", tags=["clientes"])
service = ClienteService()


@router.get("")
def listar_clientes():
    return [cliente.__dict__ for cliente in service.listar_todos()]


@router.get("/{cliente_id}")
def buscar_cliente(cliente_id: int):
    try:
        return service.buscar_por_id(cliente_id).__dict__
    except BusinessException as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("")
def cadastrar_cliente(request: ClienteCreate):
    return service.cadastrar(request).__dict__


@router.get("/desconto/calcular")
def calcular_desconto(valor: float, percentual: float):
    try:
        return {"valor_final": service.calcular_desconto(valor, percentual)}
    except BusinessException as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
