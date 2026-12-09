with open("input.txt", "r") as f:
    programa = f.read().strip()
COLORES = "roygbv"
def distancia(actual, destino):
    a = COLORES.index(actual)
    d = COLORES.index(destino)
    resultado = (d - a) % 6
    if resultado == 0:
        resultado = 6
    return resultado
def parte1(programa):
    posicion = 0
    total = 0
    for instruccion in programa:
        pasos = distancia(
            COLORES[posicion],
            instruccion
        )
        total += pasos
        posicion = (posicion + pasos) % 6
    return total
def parte2(programa):
    ordenado = sorted(
        programa,
        key=lambda color: distancia("r", color),
        reverse=True
    )
    return parte1(ordenado)
print("Parte 1:", parte1(programa))
print("Parte 2:", parte2(programa))
