from funcoes_gerais.executa_rede import *

def validar(entrada, pesos, bias, limiar, target, printar):
    output = executa_rede(entrada, pesos, bias, limiar, printar)
    erro = target - output
    
    if printar == True:
        print("erro:", erro)

    return erro