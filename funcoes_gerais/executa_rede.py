from funcoes_gerais.funções import *

def executa_rede(entrada, pesos, bias, limiar, printar):
    net = net_fun(entrada, pesos, bias) # net entra 1 "linha" de dados por vez para todas as entradas e pesos
    output = funcao_fun(net, limiar)
    if printar == True:  
        print("output:", output)
    
    return output