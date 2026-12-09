from collections import Counter
from math import prod
with open("input.txt", "r") as f:
    numeros = [int(x) for x in f.read().split()]
contador = Counter(numeros)
tres_mayores = contador.most_common(3)
resultado1 = prod(numero for numero, veces in tres_mayores)
print("Parte 1:", resultado1)
tres_menores = contador.most_common()[-3:]
resultado2 = prod(numero for numero, veces in tres_menores)
print("Parte 2:", resultado2)
