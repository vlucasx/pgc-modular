# Treinamento:
# pesos usados
# bias usado
# numero de rodadas

# erros totais
# porcentagem de erros

def gerar_relatorio(pesos_finais, bias_final, rodadas, erros_treino, taxa_acerto_treino, saida_validacao):


    relatorio = 'Treinamento\n'
    relatorio = relatorio+'pesos:'+str(pesos_finais)+"\n"
    relatorio = relatorio+'bias:'+str(bias_final)+'\n'
    relatorio = relatorio+'rodadas:'+str(rodadas)+'\n'
    relatorio = relatorio+'\n'
    relatorio = relatorio+'erros treino:'+str(erros_treino)+'\n'
    relatorio = relatorio+'taxa de acerto treino:'+str(taxa_acerto_treino)+'%\n'

    print(relatorio)

    return relatorio