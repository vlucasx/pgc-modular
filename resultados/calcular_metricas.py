from resultados.conta_erros import *

def calcular_metricas(lista_entradas, lista_entradas_validacao, pesos_finais,  bias_final, limiar, targets, targets_validacao, printar):
    # erros treino:
    erros_treino = conta_erros(lista_entradas, pesos_finais,  bias_final, limiar, targets, False)
    tx_acerto_treino = taxa_acerto(lista_entradas, erros_treino)
    # erros validação:
    erros_validacao = conta_erros(lista_entradas_validacao, pesos_finais,  bias_final, limiar, targets_validacao, printar)
    tx_acerto_validacao = taxa_acerto(lista_entradas_validacao, erros_validacao)

    return erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao