import heapq
from collections import deque
DIRECCIONES = {
    "U": (-1, 0),
    "R": (0, 1),
    "D": (1, 0),
    "L": (0, -1)
}
OPUESTAS = {
    "U": "D",
    "R": "L",
    "D": "U",
    "L": "R"
}
def distancias_mapa(mapa):
    h, w = len(mapa), len(mapa[0])
    centro_r, centro_c = h // 2, w // 2
    puertas = {
        "U": (0, centro_c),
        "R": (centro_r, w - 1),
        "D": (h - 1, centro_c),
        "L": (centro_r, 0)
    }
    resultado = {}
    for inicio, posicion in puertas.items():
        if mapa[posicion[0]][posicion[1]] == "#":
            resultado[inicio] = {}
            continue
        cola = deque([(posicion[0], posicion[1], 0)])
        vistos = {(posicion[0], posicion[1])}
        dist = {}
        while cola:
            r, c, pasos = cola.popleft()
            for nombre, (dr, dc) in DIRECCIONES.items():
                if (r, c) == puertas[nombre]:
                    dist[nombre] = pasos
                nr, nc = r + dr, c + dc
                if (0 <= nr < h and 0 <= nc < w
                        and mapa[nr][nc] == "."
                        and (nr, nc) not in vistos):
                    vistos.add((nr, nc))
                    cola.append((nr, nc, pasos + 1))
        resultado[inicio] = dist
    return resultado
def dijkstra(grafo, inicio):
    dist = {inicio: 0}
    cola = [(0, inicio)]
    while cola:
        coste, nodo = heapq.heappop(cola)
        if coste != dist[nodo]:
            continue
        for vecino, peso in grafo[nodo]:
            nuevo = coste + peso
            if nuevo < dist.get(vecino, float("inf")):
                dist[vecino] = nuevo
                heapq.heappush(cola, (nuevo, vecino))
    return dist
def distancias_recursivas(plantilla, dist_base):
    n = len(plantilla)
    grafo = {}
    for r in range(n):
        for c in range(n):
            tipo = plantilla[r][c]
            dist = dist_base[tipo]
            for lado1 in DIRECCIONES:
                nodo1 = (r, c, lado1)
                for lado2, peso in dist[lado1].items():
                    nodo2 = (r, c, lado2)
                    grafo.setdefault(nodo1, []).append(
                        (nodo2, peso)
                    )
                dr, dc = DIRECCIONES[lado1]
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n:
                    otro = (nr, nc, OPUESTAS[lado1])
                    grafo.setdefault(nodo1, []).append(
                        (otro, 1)
                    )
    centro = n // 2
    puertas = {
        "U": (0, centro, "U"),
        "R": (centro, n - 1, "R"),
        "D": (n - 1, centro, "D"),
        "L": (centro, 0, "L")
    }
    resultado = {}
    for nombre, nodo in puertas.items():
        resultado[nombre] = dijkstra(grafo, nodo)
    return {
        lado1: {
            lado2: resultado[lado1][nodo]
            for lado2, nodo in puertas.items()
            if nodo in resultado[lado1]
        }
        for lado1 in puertas
    }
def leer_esquema(texto):
    bloques = re.split(r'Room "(.+)":', texto)
    recursivas = {}
    normales = {}
    for i in range(1, len(bloques), 2):
        nombre = bloques[i]
        contenido = bloques[i + 1].strip().splitlines()
        recursivas[nombre] = [
            fila.strip() for fila in contenido[:5]
        ]
        normales[nombre] = [
            fila.strip() for fila in contenido[5:10]
        ]
    return recursivas, normales
def resolver_dia12(texto):
    recursivas, normales = leer_esquema(texto)
    distancias = {
        nombre: distancias_mapa(mapa)
        for nombre, mapa in normales.items()
    }
    for nivel in range(8):
        nuevas = {}
        for nombre, plantilla in recursivas.items():
            nuevas[nombre] = distancias_recursivas(
                plantilla, distancias
            )
        distancias = nuevas
    return distancias["T"]["L"]["R"]
if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as archivo:
        datos = archivo.read()
    print("Resultado día 12:", resolver_dia12(datos))
