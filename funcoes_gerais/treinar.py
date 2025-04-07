from funcoes_gerais.funcoes import *

def treinar(lista_entradas, targets, pesos, bias, tx, limiar, max_rodadas, printar):

    for r in range(max_rodadas):
        i=0
        errou = False
        for entradas in lista_entradas:
            net = net_fun(entradas, pesos, bias) # net entra 1 "linha" de dados por vez para todas as entradas e pesos
            output = funcao_fun(net, limiar)
            erro = erro_fun(targets[i],output)
            pesos = pesos_fun(pesos,tx, erro, entradas)
            bias = bias_fun(bias, tx, erro)
            i=i+1
            if erro != 0:
                errou = True
        
        rodadas = r+1 # começa do 0, por isso soma +1
        if errou == False:
            break

    if printar == True:  
        print("pesos: ", pesos)
        print("bias:", bias)
        print("rodadas:", rodadas)
    
    return pesos, bias, rodadas, limiar


