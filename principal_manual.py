from funcoes_gerais.treinar import *
from funcoes_gerais.executa_rede import *
from resultados.conta_erros import *

# parâmetros
lista_entradas = [[0],[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]]
targets = [0,0,0,0,0,0,0,1,1,1,1]
pesos = [0]
bias = 0
tx = 0.1
limiar = 1
max_rodadas = 100
printar = True

# saida=treinar(lista_entradas, targets, pesos, bias, tx, limiar, max_rodadas, printar)

# entrada, pesos, bias, limiar, printar
executa_rede([7], [0.3], -0.9, 1, False)

# lista_entradas, pesos, bias, limiar, targets, printar
conta_erros(lista_entradas, [0.3],  -0.9, 1, targets, True)
