from funcoes_gerais.treinar import *
from funcoes_gerais.executa_rede import *
from funcoes_gerais.validar import *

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
executa_rede([7], [0.3], -0.8999999999999999, 1, True)
# entrada, pesos, bias, limiar, target, printar
validar([1,1], [0.4,0.4],  0.4, 1, 1, printar)
