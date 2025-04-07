# Treinamento:
# pesos usados
# bias usado
# numero de rodadas

# erros totais
# porcentagem de erros

def gerar_relatorio(pesos_finais, bias_final, limiar_final, rodadas, erros_treino, taxa_acerto_treino, erros_validacao, tx_acerto_validacao):


    relatorio = 'Treinamento\n'
    relatorio = relatorio+'pesos:'+str(pesos_finais)+"\n"
    relatorio = relatorio+'bias:'+str(bias_final)+'\n'
    relatorio = relatorio+'limiar final:'+str(limiar_final)+'\n'
    relatorio = relatorio+'rodadas:'+str(rodadas)+'\n'
    relatorio = relatorio+'\n'
    relatorio = relatorio+'erros treino:'+str(erros_treino)+'\n'
    relatorio = relatorio+'taxa de acerto treino:'+str(taxa_acerto_treino)+'%\n'
    relatorio = relatorio+'\n'
    relatorio = relatorio+'Validação\n'
    relatorio = relatorio+'erros validação:'+str(erros_validacao)+'%\n'
    relatorio = relatorio+'taxa de acerto validação:'+str(tx_acerto_validacao)+'%\n'


    print(relatorio)

    return relatorio
