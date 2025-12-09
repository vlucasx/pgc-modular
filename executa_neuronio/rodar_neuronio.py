from funcoes_gerais.treinar import *
from manipula_arquivos.separa_dados_treino_e_validacao import *
from resultados.calcular_metricas import *

def principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun, tipo_fun, plotar):
    # treinamento:
    pesos_finais, bias_final,rodadas, limiar_final, porc_erros_por_rodada=treinar(lista_entradas_treinamento, targets_treinamento, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun, tipo_fun)
    # validação e cálculo de métricas:
    erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao=calcular_metricas(lista_entradas_treinamento,lista_entradas_validacao,targets_treinamento,targets_validacao, pesos_finais,bias_final,limiar_final,printar, tipo_fun, porc_erros_por_rodada, plotar)
    # gerar relatório:
    relatorio = gerar_relatorio(pesos_finais, bias_final, limiar_final, rodadas, erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao, desloc_fun, tipo_fun)

    return relatorio
