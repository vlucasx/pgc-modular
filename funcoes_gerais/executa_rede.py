from funcoes_gerais.funcoes import *

def executa_rede(entrada, pesos, bias, limiar, printar, tipo_fun):
    desloc = limiar
    net = net_fun(entrada, pesos, bias) # net entra 1 "linha" de dados por vez para todas as entradas e pesos
    output = escolhe_fun_ativacao(net, limiar, tipo_fun)
    # if printar == True:  
    #     print("output:", output)
    
    return output