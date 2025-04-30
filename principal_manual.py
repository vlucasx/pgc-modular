from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *

# parâmetros
lista_entradas_treinamento = [[1],[1.5],[8.2],[8.4],[8.6],[8.8],[9],[9.8],[10.1],[14],[14.2],[14.5],[15],[15.2],[15.4]]
targets_treinamento = [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1]
lista_entradas_validacao = [[0]]
targets_validacao = [0]
# lista_entradas_treinamento = [[0,0],[0,1],[1,0],[1,1]]
# targets_treinamento = [0,0,0,1]
# lista_entradas_validacao = [[0,1],[1,1]]
# targets_validacao = [0,1]
pesos = [0]
bias = 0
tx = 0.01
velocidade = 0.001
limiar = 0
max_rodadas = 200
printar = True
desloc_fun = False
tipo_fun = 'degrau' # opções: sigmoide, degrau, identidade
plotar = False
relatorio = principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun, tipo_fun, plotar)
salva_arquivo("relatorio_treino_e_validacao.txt", relatorio)
