from collections import deque

labirinto = {
  1: [2, 3],
  2: [4],
  3: [4, 5],
  4: [],
  5: []
}

def dfs(labirinto, inicio, visitadas=None):
  if visitadas is None:
    visitadas = set()

    print(f"visitando portas do labirinto a partir da porta {inicio}")
    visitadas.add(inicio)

    for vizinha in labirinto[inicio]:
      if vizinha not in visitadas:
        dfs(labirinto, vizinha, visitadas)

        return visitadas
      
def bfs(labirinto, inicio):
  visitadas = set()
  fila = deque([inicio])

  while fila:
    porta = fila.popleft()
    if porta not in visitadas:
      print(f"visitando portas do labirinto a partir da porta {porta}")
      visitadas.add(porta)
      fila.extend(labirinto[porta])

  return visitadas

print(" resultado em profundidade (DFS):", dfs(labirinto, 1))

print(" resultado em largura (BFS):", bfs(labirinto, 1))
