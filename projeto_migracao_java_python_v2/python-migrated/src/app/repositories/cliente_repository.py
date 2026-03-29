from src.app.models.cliente_model import Cliente


class ClienteRepository:
    def __init__(self) -> None:
        self._banco: dict[int, Cliente] = {}
        self._sequence = 1

    def find_all(self) -> list[Cliente]:
        return list(self._banco.values())

    def find_by_id(self, cliente_id: int) -> Cliente | None:
        return self._banco.get(cliente_id)

    def save(self, cliente: Cliente) -> Cliente:
        if cliente.id is None:
            cliente.id = self._sequence
            self._sequence += 1
        self._banco[cliente.id] = cliente
        return cliente
