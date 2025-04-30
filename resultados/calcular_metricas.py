from resultados.conta_erros import *
from visualizar.ponto_de_corte import *
from visualizar.plota_ponto_de_corte import *
from visualizar.curva_aprendizado import *

def calcular_metricas(lista_entradas_treinamento, lista_entradas_validacao,  targets_treinamento, targets_validacao, pesos_finais,  bias_final, limiar, printar, tipo_fun, porc_erros_por_rodada, plotar):
    # erros treino:
    erros_treino = conta_erros(lista_entradas_treinamento, targets_treinamento, pesos_finais,  bias_final, limiar, False, tipo_fun)
    tx_acerto_treino = taxa_acerto(lista_entradas_treinamento, erros_treino)
    # erros validação:
    erros_validacao = conta_erros(lista_entradas_validacao, targets_validacao, pesos_finais, bias_final, limiar, printar, tipo_fun)
    tx_acerto_validacao = taxa_acerto(lista_entradas_validacao, erros_validacao)

    # plot curva de erros:
    if plotar == True:
        plotar_curva_porc_de_erros(porc_erros_por_rodada)

    # ponto, reta, plano, hiperplano de corte:
    if len(pesos_finais) == 1:
        ponto_corte_em_x1 = calcula_ponto_corte_1D(limiar, bias_final, pesos_finais)
        pares = list(zip(lista_entradas_treinamento, targets_treinamento))
        plota_ponto_corte_1D(pares, ponto_corte_em_x1)
        print("ponto de corte x1:", ponto_corte_em_x1)

    
    if len(pesos_finais) == 2:
        ponto_corte_em_x1, ponto_corte_em_x2 = calcula_ponto_corte_2D(limiar, bias_final, pesos_finais[0], pesos_finais[1])
        pares = list(zip(lista_entradas_treinamento, targets_treinamento))
        pares = [(x[0][0], x[0][1], x[1]) for x in pares]
        coord_ponto_corte_1 = (ponto_corte_em_x1,0)
        coord_ponto_corte_2 = (0, ponto_corte_em_x2)
        plota_reta_corte_2D(pares, coord_ponto_corte_1, coord_ponto_corte_2)
        print("ponto de corte x1:", ponto_corte_em_x1)
        print("ponto de corte x2:", ponto_corte_em_x2)


    if len(pesos_finais) == 3:
        tuplas = [tuple(item1 + [item2]) for item1, item2 in zip(lista_entradas_treinamento, targets_treinamento)]
        ponto_corte_em_x1, ponto_corte_em_x2, ponto_corte_em_x3 = calcula_ponto_corte_3D(limiar, bias_final, pesos_finais[0], pesos_finais[1], pesos_finais[2])
        coord_ponto_corte_1 = (ponto_corte_em_x1,0,0)
        coord_ponto_corte_2 = (0,ponto_corte_em_x2,0) 
        coord_ponto_corte_3 = (0,0,ponto_corte_em_x3)
        plot_pontos_e_plano(tuplas, coord_ponto_corte_1, coord_ponto_corte_2, coord_ponto_corte_3)
        print("ponto de corte x1:", ponto_corte_em_x1)
        print("ponto de corte x2:", ponto_corte_em_x2)
        print("ponto de corte x3:", ponto_corte_em_x3)


    return erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao

