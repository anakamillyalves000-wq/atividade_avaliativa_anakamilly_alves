from calculadora import calcular_total

def test_calcular_total():
    assert calcular_total(2,3) == 6

def test_calcular_total():
    assert calcular_total(5,6) == 30

def test_calcular_total():
    assert calcular_total(5,4) == 20


def erro_calcular_total():
    assert calcular_total(2,2) == 5

def erro_calcular_total():
    assert calcular_total(3,4) == 15
