from collections import deque

def vecinos(matriz, nodo):
    filas = len(matriz)
    cols = len(matriz[0])
    (x, y) = nodo
    movimientos = [(1,0), (-1,0), (0,1), (0,-1)] # 4 Direcciones
    resultado = []
    for dx, dy in movimientos:
        nx, ny = x + dx, y + dy
        # dentro de la matriz y es libre(0)
        if 0 <= nx < filas and 0 <= ny < cols and matriz[nx][ny] == 0:
            resultado.append((nx, ny))
    return resultado

def reconstruir_camino(came_from, inicio, fin):
    actual = fin
    camino = [actual]
    while actual != inicio:
        actual = came_from[actual]
        camino.append(actual)
    camino.reverse()
    return camino

def bfs_camino_mas_corto(matriz, inicio, fin):
    cola = deque()
    cola.append(inicio)

    visitados = set()
    visitados.add(inicio)

    came_from = {}

    while cola:
        actual = cola.popleft()

        if actual == fin:
            return reconstruir_camino(came_from, inicio, fin)
        
        for v in vecinos(matriz, actual):
            if v not in visitados:
                visitados.add(v)
                came_from[v] = actual
                cola.append(v)

    return None

if __name__ == "__main__":
    matriz = [
        [0,0,0,0,0],
        [1,1,0,1,0],
        [0,0,0,1,0],
        [0,1,0,0,0],
        [0,0,0,1,0]
    ]
    inicio = (0,0)
    fin = (4,0)

    camino = bfs_camino_mas_corto(matriz, inicio, fin)
    if camino:
        print("Camino encontrado", camino)
        print("Costo total:", len(camino)-1)
    else:
        print("No hay camino posible")