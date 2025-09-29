from collections import deque

class Tecnicas: 
  
  def bfs(self, grafo, inicio, fim):
    fila = deque()
    fila.append((inicio, [inicio], 0)) # nó atual, caminho até o nó final, custo acumulado

    nos_visitados = set()
    arvore_busca = []  

    while fila: 
      atual, caminho, custo = fila.popleft() 

      arvore_busca.append((atual, list(caminho), custo))

      if atual == fim:
        return caminho, custo, arvore_busca
      
      if atual not in nos_visitados:
        nos_visitados.add(atual)

        vizinhos_com_peso = []
        for vizinho in grafo.neighbors(atual):
            peso = grafo[atual][vizinho]['weight']
            vizinhos_com_peso.append((vizinho, peso))
        
        # Ordena vizinhos por peso (do menor para o maior)
        vizinhos_ordenados = sorted(vizinhos_com_peso, key=lambda x: x[1])
        
        # Adiciona na fila
        for vizinho, peso in vizinhos_ordenados:
            fila.append((vizinho, caminho + [vizinho], custo + peso))
    
    return None, None, arvore_busca
    

  def dfs(self, grafo, inicio, fim):
    pilha = [(inicio, [inicio], 0)]

    nos_visitados = set()
    arvore_busca = []  

    while pilha: 
      atual, caminho, custo = pilha.pop() 
      arvore_busca.append((atual, list(caminho), custo))

      if atual == fim:
        return caminho, custo, arvore_busca
      
      if atual not in nos_visitados:
        nos_visitados.add(atual)

        vizinhos_com_peso = []
        for vizinho in grafo.neighbors(atual):
            peso = grafo[atual][vizinho]['weight']
            vizinhos_com_peso.append((vizinho, peso))
        
        # Ordena vizinhos por peso (do maior para o menor por causa do pop())
        vizinhos_ordenados = sorted(vizinhos_com_peso, key=lambda x: x[1], reverse=True)
        
        # Adiciona na pilha 
        for vizinho, peso in vizinhos_ordenados:
            pilha.append((vizinho, caminho + [vizinho], custo + peso))
    
    return None, None, arvore_busca