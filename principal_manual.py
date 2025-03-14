from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *

# parâmetros
lista_entradas_treinamento = [[0],[1],[2],[3],[4],[5],[6],[7],[8],[9],[10],[11],[11],[11],[11],[11],[11],[11],[12],[12],[13]]
targets_treinamento = [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
lista_entradas_validacao = [[14],[16],[15],[-1],[-5]]
targets_validacao = [1,1,1,0,0]
pesos = [0]
bias = 0
tx = 0.1
limiar = 1
max_rodadas = 100
printar = True

relatorio = principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos, bias, tx, limiar, max_rodadas, printar)
salva_arquivo("relatorio_treino_e_validacao.txt", relatorio)
