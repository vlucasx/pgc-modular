import matplotlib.pyplot as plt
import os

def plota_curva_erros_uma_ou_duas_listas(
    treino_porc_erros_por_rodada,
    teste_porc_erros_por_rodada=None,
    titulo="Gráfico de Erros",
    salvar=False,
    caminho_arquivo=None
):
    """
    Plota curva(s) de erros.
    
    - treino_porc_erros_por_rodada: lista ou array (sempre obrigatório)
    - teste_porc_erros_por_rodada: lista ou array (opcional)
    - salvar: se True, salva no caminho_arquivo (obrigatório nesse caso)
    """
    # Criando eixo X
    epocas = list(range(1, len(treino_porc_erros_por_rodada) + 1))

    # Criar figura e eixo
    fig, ax = plt.subplots()

    # Sempre plota o treino
    ax.plot(epocas, treino_porc_erros_por_rodada, label='Treino', color='blue')

    # Plota teste se fornecido
    if teste_porc_erros_por_rodada is not None:
        if len(teste_porc_erros_por_rodada) != len(treino_porc_erros_por_rodada):
            raise ValueError("As listas de treino e teste devem ter o mesmo tamanho.")
        ax.plot(epocas, teste_porc_erros_por_rodada, label='Teste', color='orange')

    # Configurações do gráfico
    ax.set_xlabel('Épocas')
    ax.set_ylabel("Porcentagem de Erros")
    ax.set_title(titulo)
    ax.grid(True)
    ax.legend()

    if salvar:
        if not caminho_arquivo:
            raise ValueError("Você precisa fornecer o caminho_arquivo para salvar o gráfico.")
        os.makedirs(os.path.dirname(caminho_arquivo), exist_ok=True)
        fig.savefig(caminho_arquivo, dpi=300, bbox_inches='tight')
        plt.close(fig)
    else:
        plt.show()



# plotar_curva_erros_duas_listas(
#     treino_porc_erros_por_rodada=[10, 8, 6, 5, 3],
#     teste_porc_erros_por_rodada=[12, 10, 7, 6, 4],
#     titulo="Erro por época",
#     salvar=True,
#     caminho_arquivo="resultados/erros_treino_teste.png"
# )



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