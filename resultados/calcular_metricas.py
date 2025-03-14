from resultados.conta_erros import *

def calcular_metricas(lista_entradas_treinamento, lista_entradas_validacao,  targets_treinamento, targets_validacao, pesos_finais,  bias_final, limiar, printar):
    # erros treino:
    erros_treino = conta_erros(lista_entradas_treinamento, targets_treinamento, pesos_finais,  bias_final, limiar, False)
    tx_acerto_treino = taxa_acerto(lista_entradas_treinamento, erros_treino)
    # erros validação:
    erros_validacao = conta_erros(lista_entradas_validacao, targets_validacao, pesos_finais, bias_final, limiar, printar)
    tx_acerto_validacao = taxa_acerto(lista_entradas_validacao, erros_validacao)

    return erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao