from src.app.exceptions.app_exceptions import BusinessException
from src.app.models.cliente_model import Cliente
from src.app.repositories.cliente_repository import ClienteRepository
from src.app.schemas.cliente_schema import ClienteCreate


class ClienteService:
    def __init__(self, repository: ClienteRepository | None = None) -> None:
        self.repository = repository or ClienteRepository()

    def listar_todos(self) -> list[Cliente]:
        return self.repository.find_all()

    def buscar_por_id(self, cliente_id: int) -> Cliente:
        cliente = self.repository.find_by_id(cliente_id)
        if cliente is None:
            raise BusinessException("Cliente não encontrado")
        return cliente

    def cadastrar(self, request: ClienteCreate) -> Cliente:
        cliente = Cliente(
            id=None,
            nome=request.nome,
            email=request.email,
            limite_credito=request.limite_credito,
        )
        return self.repository.save(cliente)

    def calcular_desconto(self, valor: float, percentual: float) -> float:
        if percentual < 0 or percentual > 100:
            raise BusinessException("Percentual inválido")
        return valor - (valor * percentual / 100)
