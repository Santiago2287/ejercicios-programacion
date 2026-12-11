# Saldo de inventario por SKU

Ejercicio de Python para practicar diccionarios, ciclos y validación de salidas. La función `saldo_por_sku(movimientos)` recorre los movimientos en orden y devuelve el saldo final de cada producto registrado.

## Datos de entrada

Cada movimiento tiene un `sku`, un `tipo` (`"entrada"` o `"salida"`) y una `cantidad` no negativa. En la versión que probé, una entrada de cero registra el producto con saldo cero. Si una salida supera el saldo disponible, se omite. Si la lista está vacía, el resultado es `{}`.

| SKU | Tipo | Cantidad |
|---|---|---:|
| A | entrada | 8 |
| B | entrada | 0 |
| A | salida | 3 |
| B | salida | 1 |
| A | entrada | 2 |

El resultado de la función es `{'A': 7, 'B': 0}`. La salida de una unidad de B se omite porque su saldo es cero.

## De la primera versión funcional a la versión pulida

### Primera versión funcional

Al principio inicializaba cada SKU con un `if`. En la rama de salida tenía otro `if` que brincaba el movimiento con `continue` si la cantidad superaba el saldo. Este ejemplo conserva esa lógica.

```python
def saldo_por_sku(movimientos):
    stock = {}

    if not movimientos:
        return stock

    for movimiento in movimientos:
        sku = movimiento["sku"]
        cantidad = movimiento["cantidad"]

        if sku not in stock:
            stock[sku] = 0

        if movimiento["tipo"] == "entrada":
            stock[sku] += cantidad
        else:
            if cantidad > stock[sku]:
                continue
            stock[sku] -= cantidad

    return stock
```

### Cambios que hice

1. Quité el regreso temprano para la lista vacía. El `for` ya hace cero vueltas y la función devuelve `{}` al final.
2. Cambié el `if sku not in stock` y la asignación inicial por `stock.setdefault(sku, 0)`.
3. Junté el `else` y su `if` en un `elif`. En la primera versión, si `cantidad > stock[sku]`, brincaba la resta. En la versión pulida, resto cuando `cantidad <= stock[sku]`. Si el saldo es 5 y piden 6, ninguna resta se ejecuta. Si piden exactamente 5, el saldo queda en cero.

Así quedó el cuerpo del ciclo:

```python
sku = movimiento["sku"]
cantidad = movimiento["cantidad"]
stock.setdefault(sku, 0)

if movimiento["tipo"] == "entrada":
    stock[sku] += cantidad
elif cantidad <= stock[sku]:
    stock[sku] -= cantidad
```

## Decisiones que tomé

**Un diccionario para acumular por producto.** La clave es el SKU y el valor es su saldo. Guardé el SKU en una variable para reutilizarlo cada vez que leo o actualizo el diccionario.

**Inicialicé con `setdefault` para poder usar `+=` y `-=`.** En mi versión, `stock.setdefault(sku, 0)` crea la clave con cero la primera vez. Si ya existe, conserva el saldo que llevaba. De esta forma, `stock[sku] += cantidad` puede leer el valor que necesita antes de sumar.

**Verifiqué el saldo antes de restar.** Uso `elif cantidad <= stock[sku]` después del caso de entrada. Para los dos tipos de movimiento que maneja el ejercicio, esto permite hacer la resta cuando la salida es menor o igual al saldo. Si pido sacar exactamente el saldo disponible, queda en cero.

**Quité el `if not movimientos`.** Con una lista vacía, el `for` hace cero vueltas y la función llega a `return stock` con el diccionario vacío.

## Para recordar cuándo usar `get` o `setdefault`

Con un diccionario vacío, las dos llamadas devuelven cero. **La diferencia está en cómo queda `stock` justo después.**

```python
stock = {}
saldo = stock.get("Q", 0)
print(saldo)  # 0
print(stock)  # {}

stock = {}
saldo = stock.setdefault("Q", 0)
print(saldo)  # 0
print(stock)  # {'Q': 0}
```

Si `Q` ya tenía, por ejemplo, 5 unidades, las dos llamadas devuelven 5 y conservan ese valor.

**Con `setdefault`, puedo actualizar con `+=`.** `stock[sku] += cantidad` primero lee el saldo guardado. Si el SKU aún falta, da `KeyError`. La llamada a `setdefault` deja la clave lista antes de sumar.

```python
stock.setdefault(sku, 0)
stock[sku] += cantidad
```

**Con `get`, uso la variable `saldo` para calcular el nuevo valor.** `stock[sku] = saldo + cantidad` usa ese número y la asignación crea o actualiza la clave.

```python
saldo = stock.get(sku, 0)
stock[sku] = saldo + cantidad
```

Si entra Q con 8 unidades, las dos formas pueden terminar en `{'Q': 8}`. La diferencia se nota si el primer movimiento de Q es una salida de 1 unidad y se omite antes de guardar un nuevo saldo. Con `get`, Q queda fuera de `stock`. Con `setdefault`, ya quedó guardado como `{'Q': 0}`.

## Errores que me ayudaron a entenderlo

- **`KeyError` con `+=`.** Python primero lee el valor anterior de la clave. Si la clave falta, la suma se detiene.
- **El saldo volvía a cero en cada vuelta.** Tenía `stock[sku] = 0` dentro del ciclo sin condición. Al repetirse el SKU, esa línea sobrescribía lo acumulado.
- **El editor marcaba `saldo`.** Escribí `saldo = stock.setdefault(sku, 0)` y luego actualicé el diccionario con `+=`. Como nunca leía la variable `saldo`, podía quitar la asignación y dejar la llamada a `setdefault`.
- **`pass` dejaba correr el resto de la vuelta.** Si quiero omitir un movimiento con cantidad inválida, puedo usar `continue` antes de inicializar el SKU. Si quiero que la función avise del dato inválido y se detenga, puedo usar `raise ValueError`.

## Casos para comprobar

| Caso | Resultado esperado en esta versión |
|---|---|
| Lista vacía | `{}` |
| Entrada de 8 y salida de 3 para A | `{'A': 5}` |
| Entrada de 3 y salida de 3 para A | `{'A': 0}` |
| Salida de 1 para B como primer movimiento | `{'B': 0}` con `setdefault` |
