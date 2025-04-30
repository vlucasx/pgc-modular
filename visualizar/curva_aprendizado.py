import matplotlib.pyplot as plt

def plotar_curva_porc_de_erros(porc_erros_por_rodada):
    # Criando os valores do eixo X com base nas épocas
    epocas = list(range(1, len(porc_erros_por_rodada) + 1))

    # Plotando o gráfico
    plt.plot(epocas, porc_erros_por_rodada, marker='o')
    plt.xlabel('Épocas')
    plt.ylabel("Porcentagem de Erros")
    plt.title('Porcentagem de erros por época')
    plt.grid(True)
    plt.show()