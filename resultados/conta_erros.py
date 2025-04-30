from funcoes_gerais.executa_rede import *
from gera_relatorios.resultado_treinamento import *
def conta_erros(lista_entradas, targets, pesos, bias, limiar, printar, tipo_fun):
    erros = 0
    i=0
    for entrada in lista_entradas:
        output = executa_rede(entrada, pesos, bias, limiar, printar, tipo_fun)
        erro = targets[i] - output
        i=i+1
        if erro != 0:
            erros = erros+1

    if printar == True:
        print("erros:", erros)

    return erros

def taxa_acerto(lista_entradas, erros):
    total = len(lista_entradas)
    if erros == 0:
        return 100
    else:
        tx_acerto = (1-((erros)/total))*100
    
    return tx_acerto
