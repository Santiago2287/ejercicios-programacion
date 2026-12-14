from inventario import saldo_por_sku
import pytest


@pytest.mark.parametrize(
    "cantidad_salida, saldo_esperado", 
    [
        (3,2),
        (5,0),
        (6,5),
    ],
)
def test_calcula_el_saldo_despues_de_una_salida(cantidad_salida, saldo_esperado):
    movimientos = [
        {"sku": "A", "tipo": "entrada", "cantidad": 5},
        {"sku": "A", "tipo": "salida", "cantidad": cantidad_salida},
    ]

    assert saldo_por_sku(movimientos) == {"A":saldo_esperado}

