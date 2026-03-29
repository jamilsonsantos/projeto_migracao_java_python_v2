from src.app.services.cliente_service import ClienteService


def test_calcular_desconto():
    service = ClienteService()
    assert service.calcular_desconto(100, 10) == 90
