import re
def resolver(datos):
    acc = 2026
    for linea in datos.strip().splitlines():
        linea = linea.strip()
        condicion = re.search(r"if acc ([<>]) (-?\d+)", linea)
        if condicion:
            operador, limite = condicion.groups()
            limite = int(limite)
            if operador == "<" and not acc < limite:
                continue
            if operador == ">" and not acc > limite:
                continue
        suma = re.match(r"acc = acc \+ (-?\d+)", linea)
        resta = re.match(r"acc = (-?\d+) - acc", linea)
        if suma:
            acc += int(suma.group(1))
        elif resta:
            acc = int(resta.group(1)) - acc
    return acc
if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as archivo:
        datos = archivo.read()
    print("Resultado día 11:", resolver(datos))
