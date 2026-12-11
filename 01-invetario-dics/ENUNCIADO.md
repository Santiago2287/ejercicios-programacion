# Ejercicio 1 — Saldo de inventario por SKU

Escribe una función `saldo_por_sku(movimientos)` que reciba una lista
de movimientos y devuelva un diccionario con el saldo final de cada SKU.

Cada movimiento contiene `sku`, `tipo` y `cantidad`. El tipo puede ser
`"entrada"` o `"salida"`.

## Reglas

1. Cada producto empieza con saldo de 0.
2. Una entrada suma unidades y una salida las resta.
3. Si un SKU aparece varias veces, acumula sus movimientos.
4. Si la lista está vacía, devuelve `{}`.
5. Si una cantidad es cero o negativa, rechaza el movimiento e indica el error.

## Entrega

Incluye la función, un ejemplo con entradas y salidas y una breve
explicación de cómo conservas el saldo cuando se repite un SKU.