import tecnicas
from grafo import grafo

def iniciarSistema():
    while True:
        cidadeEntrada = input("Digite a cidade de entrada ('sair' para encerrar): ")
        if cidadeEntrada.lower() == 'sair':
            print("Encerrando o programa.")
            break
        cidadeSaida = input("Digite a cidade de saída: ")
        tecnicaEscolhida = input("Digite a técnica desejada (bfs ou dfs): ").lower()

        if tecnicaEscolhida == 'bfs':
            caminho, custo, arvore = tecnicas.Tecnicas().bfs(grafo, cidadeEntrada, cidadeSaida)
        elif tecnicaEscolhida == 'dfs':
            caminho, custo, arvore = tecnicas.Tecnicas().dfs(grafo, cidadeEntrada, cidadeSaida)
        else:
            print("Técnica inválida. Escolha bfs ou dfs")
            continue

        print("\nÁrvore de busca:")
        for no, caminho, custo in arvore:
            print(f"Cidade: {no}, Caminho: {caminho}, Custo: {custo} km")
        if caminho:
            print(f"\nCaminho encontrado: {caminho} com custo total de {custo} km\n")
        else:
            print("\nNão foi encontrado caminho entre as cidades informadas.\n")

iniciarSistema()