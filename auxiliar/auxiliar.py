from executa_neuronio.rodar_neuronio import *


def treina_ou_testa_rede( treino_ou_teste, atualiza_parametros_ultima_rodada, epoca, max_rodadas, qte_exemplos, qte_itens_treinar_ou_testar, lista_ex_numeros_labeled_shuffled, neuronios, lista_erros_por_tipo_numero_por_epoca_inicial, lista_erros_numero_epoca, lista_porc_erros_epoca, tx, velocidade, printar, desloc_fun, tipo_fun):

    if treino_ou_teste == 'treino':
        atualiza_variaveis = True
        print("Rodada de treino")
    if treino_ou_teste == 'teste':
        atualiza_variaveis = False
        print("Rodada de teste")

    lista_erros_por_tipo_numero_por_epoca = lista_erros_por_tipo_numero_por_epoca_inicial.copy()
    print("Rodada:", epoca,"de" , max_rodadas,"     qte exemplos:", qte_exemplos)

    if atualiza_parametros_ultima_rodada == False:
        if max_rodadas - epoca == 1:
            atualiza_variaveis = False
            print("ultima rodada, nao atualiza parametros")

    for ex_num_labeled_shuffled in lista_ex_numeros_labeled_shuffled:
        numero_sendo_treinado = ex_num_labeled_shuffled[0]
        exemplo_numero = ex_num_labeled_shuffled[1]
        neuronios, rede_errou = treinar_varios_neuronios(neuronios, atualiza_variaveis, exemplo_numero, numero_sendo_treinado, tx, velocidade, printar, desloc_fun, tipo_fun)
        if rede_errou == True: # se a rede errou:
            lista_erros_por_tipo_numero_por_epoca[numero_sendo_treinado] = lista_erros_por_tipo_numero_por_epoca[numero_sendo_treinado]+1 # então o tipo de numero da vez acumula mais um erro

    # ========= resultados ======================
    lista_erros_numero_epoca.append(lista_erros_por_tipo_numero_por_epoca)
    i=0
    erros_totais_epoca = 0
    for erro_numero_sendo_treinado in lista_erros_por_tipo_numero_por_epoca:
        porc_erros = (100*erro_numero_sendo_treinado)/(qte_exemplos)
        print("erros para o numero "+str(i)+":", erro_numero_sendo_treinado, " porc erros:", str(porc_erros)+"%")
        erros_totais_epoca = erros_totais_epoca+erro_numero_sendo_treinado
        i=i+1

    porc_erros_epoca = (100*erros_totais_epoca)/(qte_exemplos*qte_itens_treinar_ou_testar)
    print("porc erros epoca "+treino_ou_teste+":", str(porc_erros_epoca)+"%")
    print("")
    lista_porc_erros_epoca.append(porc_erros_epoca)
    return lista_porc_erros_epoca