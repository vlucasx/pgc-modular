
import matplotlib.pyplot as plt
import numpy as np

# Função para gerar a plotagem com pontos 1D
def plota_ponto_corte_1D(pontos, ponto_corte_em_x1):
    # Separando os pontos por tipo
    tipo_1_x = [x for x, tipo in pontos if tipo == 0]
    tipo_2_x = [x for x, tipo in pontos if tipo == 1]

    # Plotando os pontos
    plt.scatter(tipo_1_x, [1] * len(tipo_1_x), color='red', label='Tipo 1')  # Pontos tipo 1 (vermelhos)
    plt.scatter(tipo_2_x, [1] * len(tipo_2_x), color='blue', label='Tipo 2')  # Pontos tipo 2 (azuis)
    
    # Plotando o ponto de separação
    x_separacao = ponto_corte_em_x1
    plt.scatter(x_separacao, 1, color='green', label='Ponto de Separação', s=100, edgecolor='black')

    # Configurações do gráfico
    plt.axhline(y=1, color='black', linestyle='--')  # Linha de base (y=1)
    plt.xlabel('Posição em X')
    plt.ylabel('Posição 1D')
    plt.title('Pontos 1D com Ponto de Separação')
    plt.legend()
    
    # Exibindo o gráfico
    plt.show()

# Lista de pontos 1D (x, tipo), onde tipo 1 é um grupo e tipo 2 é outro grupo
pontos = [
    (1, 1), (2, 1), (3, 1), (4, 2), (5, 2), (6, 2),
    (7, 1), (8, 2), (9, 2), (10, 1)
]

# Ponto de separação da rede neural (vamos colocar uma posição x de exemplo)
# ponto_corte_em_x1 = 8 # Este é o ponto de separação suposto pela rede neural
# Chamando a função para plotar os pontos
# plota_ponto_corte_1D(pontos, ponto_corte_em_x1)

# Função para gerar a plotagem com pontos em 2D e reta de separação



def plota_reta_corte_2D(pontos, coord_ponto_corte_1, coord_ponto_corte_2):
    # Separando os pontos por tipo
    tipo_1_x = [x for x, y, tipo in pontos if tipo == 0]
    tipo_1_y = [y for x, y, tipo in pontos if tipo == 0]
    tipo_2_x = [x for x, y, tipo in pontos if tipo == 1]
    tipo_2_y = [y for x, y, tipo in pontos if tipo == 1]
    
    # Plotando os pontos
    plt.scatter(tipo_1_x, tipo_1_y, color='red', label='Tipo 1')  # Pontos tipo 1 (vermelhos)
    plt.scatter(tipo_2_x, tipo_2_y, color='blue', label='Tipo 2')  # Pontos tipo 2 (azuis)
    
    # Plotando a reta de separação definida pelos dois pontos de separação
    x1, y1 = coord_ponto_corte_1
    x2, y2 = coord_ponto_corte_2
    # Calculando os coeficientes da reta
    m = (y2 - y1) / (x2 - x1)  # Inclinação
    b = y1 - m * x1  # Interceptação

    # Gerando pontos para a reta de separação
    x_values = np.linspace(min(min(tipo_1_x), min(tipo_2_x)), max(max(tipo_1_x), max(tipo_2_x)), 100)
    y_values = m * x_values + b

    # Plotando a reta de separação
    plt.plot(x_values, y_values, color='green', label='Reta de Separação', linewidth=2)

    # Configurações do gráfico
    plt.xlabel('Posição em X')
    plt.ylabel('Posição em Y')
    plt.title('Pontos 2D com Reta de Separação')
    plt.legend()
    
    # Exibindo o gráfico
    plt.show()

# Lista de pontos 2D (x, y, tipo), onde tipo 1 é um grupo e tipo 2 é outro grupo
pontos = [
    (1, 4, 1), (2, 7, 1), (3, 4, 1), (4, 5, 2), (5, 6, 2), (6, 7, 2),
    (7, 8, 1), (8, 9, 2), (9, 10, 2), (10, 11, 1)
]

# Dois pontos de separação que definem a reta
# plota_ponto_corte_2D_1 = (0, 8)  # Ponto 1 da reta de separação
# plota_ponto_corte_2D_2 = (5, -10)  # Ponto 2 da reta de separação

# Chamando a função para plotar os pontos e a reta de separação
# plota_reta_corte_2D(pontos, ponto_separacao_1, ponto_separacao_2)



# ======================      PLOT EM 3D AINDA COM PROBLEMA      ====================== #     

def plot_pontos_e_plano(pontos, coord_ponto_corte_1, coord_ponto_corte_2, coord_ponto_corte_3):
    # Criação da figura e do gráfico 3D
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Separando os pontos de tipo 0 e 1
    pontos_tipo_0 = [p for p in pontos if p[3] == 0]
    pontos_tipo_1 = [p for p in pontos if p[3] == 1]

    # Plotando os pontos
    ax.scatter(*zip(*[(p[0], p[1], p[2]) for p in pontos_tipo_0]), c='r', label='Tipo 0')
    ax.scatter(*zip(*[(p[0], p[1], p[2]) for p in pontos_tipo_1]), c='b', label='Tipo 1')

    # Definindo os três pontos do plano a partir da entrada

    # Vectores definidos pelos pontos do plano
    v1 = np.array(coord_ponto_corte_1)
    v2 = np.array(coord_ponto_corte_2)
    v3 = np.array(coord_ponto_corte_3)

    # Vetores no plano
    v12 = v2 - v1
    v13 = v3 - v1

    # Normal do plano
    normal = np.cross(v12, v13)
    d = -v1.dot(normal)

    # Definindo os limites para a grade do plano
    xx, yy = np.meshgrid(np.linspace(-10, 10, 30), np.linspace(-10, 10, 30))
    zz = (-normal[0] * xx - normal[1] * yy - d) / normal[2]

    # Plotando o plano
    ax.plot_surface(xx, yy, zz, color='cyan', alpha=0.5)

    # Adicionando rótulos e legenda
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.legend()

    # Exibindo o gráfico
    plt.show()

# Lista de pontos (x, y, z, tipo)
pontos = [
    (1, 2, 3, 0), (2, 3, 4, 1), (3, 4, 5, 0),
    (4, 5, 6, 1), (5, 6, 7, 0), (6, 7, 8, 1)
]

# Três pontos que definem o plano
coord_ponto_corte_1 = (0, 0, 0)
coord_ponto_corte_2 = (1, 0, 0)
coord_ponto_corte_3 = (0, 1, 0)

# plot_pontos_e_plano(pontos, coord_ponto_corte_1, coord_ponto_corte_2, coord_ponto_corte_3)