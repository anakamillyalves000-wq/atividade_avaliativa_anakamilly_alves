from calculadora import calcular_total

def test_calcular_total():
    assert calcular_total(5,4) == 20


def test_erro_calcular_total():
    assert calcular_total(2,2) == 5

def test_erro_calcular_total():
    assert calcular_total(3,4) == 15

from calculadora import validar_pedido

def test_validar_pedido ():
    assert validar_pedido("lanche",50,20) == "Pedido valido"
 
def test_erro_validar_pedido():
    assert validar_pedido(5,20,40) == "Pedido invalido"