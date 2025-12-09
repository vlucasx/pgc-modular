# Treinamento:
# pesos usados
# bias usado
# numero de rodadas

# erros totais
# porcentagem de erros

def gerar_relatorio(pesos_finais, bias_final, limiar_final, rodadas, erros_treino, taxa_acerto_treino, erros_validacao, tx_acerto_validacao, desloc_fun, tipo_fun):

    if desloc_fun == True:
        modo_de_treino = 'usando DESLOCAMENTO da funcao de ativacao'
    else:
        modo_de_treino = 'usando BIAS'


    pesos = ''
    for peso in pesos_finais:
        pesos = pesos+str(peso)+','

    pesos = pesos[:-1]

    relatorio = '-------------Treinamento-------------\n'
    relatorio = relatorio+modo_de_treino+'\n'
    relatorio = relatorio+'pesos:'+str(pesos)+"\n"
    relatorio = relatorio+'bias:'+str(bias_final)+'\n'
    relatorio = relatorio+'limiar final:'+str(limiar_final)+'\n'
    relatorio = relatorio+'rodadas:'+str(rodadas)+'\n'
    relatorio = relatorio+'\n'
    relatorio = relatorio+'erros treino:'+str(erros_treino)+'\n'
    relatorio = relatorio+'taxa de acerto treino:'+str(taxa_acerto_treino)+'%\n'
    relatorio = relatorio+'\n'
    relatorio = relatorio+'Validacao\n'
    relatorio = relatorio+'erros validacao:'+str(erros_validacao)+'%\n'
    relatorio = relatorio+'taxa de acerto validacao:'+str(tx_acerto_validacao)+'%\n'
    relatorio = relatorio+'tipo de funcao de ativacao usada: '+str(tipo_fun)+'\n'


    print(relatorio)

    return relatorio
