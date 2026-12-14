from first_repeated import first_repeat
import pytest

@pytest.mark.parametrize(
    "Datos_entrada, Numero_retornado",
    [
        ([2,1,1,2], 1),
        ([4,3,4,3], 4),
        ([1,2,3,4], None)
    ]
)
def test_first_repeat_with_many_inputs(Datos_entrada, Numero_retornado):
    numbers= Datos_entrada
    assert first_repeat(numbers) == Numero_retornado