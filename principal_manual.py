from funcoes_gerais.treinar import *
from funcoes_gerais.executa_rede import *
from resultados.conta_erros import *
from manipula_arquivos.separa_dados_treino_e_validacao import *
from gera_relatorios.resultado_treinamento import *
from resultados.calcular_metricas import *
from manipula_arquivos.salva_arquivo import *

# parâmetros
lista_entradas = [[0],[1],[2],[3],[4],[5],[6],[7],[8],[9],[10],[11],[11],[11],[11],[11],[11],[11],[12],[12],[13]]
targets = [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
pesos = [0]
bias = 0
tx = 0.1
limiar = 1
max_rodadas = 100
porcentagem_validacao = 20
printar = True

# separa dados em treinamento e validação:
lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao = separa_dados_treino_e_validacao(lista_entradas, targets, porcentagem_validacao)
# treinamento:
pesos_finais, bias_final,rodadas=treinar(lista_entradas_treinamento, targets_treinamento, pesos, bias, tx, limiar, max_rodadas, False)
# cálculo de métricas e validação:
erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao=calcular_metricas(lista_entradas,lista_entradas_validacao,pesos_finais,bias_final,limiar,targets,targets_validacao,printar)
# gerar relatório:
relatorio = gerar_relatorio(pesos_finais, bias_final, rodadas, erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao)
salva_arquivo("relatorio_treino_e_validacao.txt", relatorio)
