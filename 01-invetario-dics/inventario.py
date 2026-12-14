movimientos = [
    {"sku": "A", "tipo": "entrada", "cantidad": 8},
    {"sku": "B", "tipo": "entrada", "cantidad": 0},
    {"sku": "A", "tipo": "salida", "cantidad": 3},
    {"sku": "B", "tipo": "salida", "cantidad": 1},
    {"sku": "A", "tipo": "entrada", "cantidad": 2},
]

def saldo_por_sku(movimientos):
    stock = {}

    for moviento in movimientos:

        sku = moviento["sku"]
        #saldo = stock.setdefault(sku, 0)
        stock.setdefault(sku,0)
        if moviento["tipo"] == "entrada":
            stock[sku] += moviento["cantidad"]
            #stock[sku] = saldo + moviento["cantidad"]
        elif moviento["cantidad"] <= stock[sku]:
            stock[sku] -= moviento["cantidad"]
        #print(stock)

    return stock

#print(saldo_por_sku(movimientos))
