import matplotlib.pyplot as plt

def plotar_curva_porc_de_erros(porc_erros_por_rodada,titulo):
    # Criando os valores do eixo X com base nas épocas
    epocas = list(range(1, len(porc_erros_por_rodada) + 1))

    # Plotando o gráfico
    plt.plot(epocas, porc_erros_por_rodada, marker='')
    plt.xlabel('Épocas')
    plt.ylabel("Porcentagem de Erros")
    plt.title(titulo)
    plt.grid(True)
    plt.show()

def media_movel(dados, janela):
    if not dados:
        return []

    resultados = []
    # Começa o loop a partir do índice da janela - 1
    # para garantir que haja dados suficientes para a primeira média.
    for i in range(len(dados) - janela + 1):
        # Pega a "janela" de dados para o cálculo.
        janela_dados = dados[i:i + janela]
        # Calcula a média da janela.
        media = sum(janela_dados) / janela
        # Adiciona o resultado à lista.
        resultados.append(media)

    return resultados

# # --- Exemplo de uso ---
# vetor_numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# tamanho_janela = 3

# media_movel_calculada = media_movel(vetor_numeros, tamanho_janela)

# print(f"Vetor original: {vetor_numeros}")
# print(f"Média móvel com janela de tamanho {tamanho_janela}: {media_movel_calculada}")