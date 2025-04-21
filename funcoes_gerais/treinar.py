from funcoes_gerais.funcoes import *
from funcoes_gerais.plasticidade_intrinseca import *

def treinar(lista_entradas, targets, pesos, bias, tx, limiar, max_rodadas, printar):
    velocidade = 0.001
    force= False
    numIt = 4
    p=0
    erro = 0
    for r in range(max_rodadas):
        erros = 0
        i=0
        errou = False
        print("")
        print('====== RODADA:', r+1)
        for entradas in lista_entradas:
            net = net_fun(entradas, pesos, bias) # net entra 1 "linha" de dados por vez para todas as entradas e pesos
            output = funcao_fun(net, limiar)
            limiar = calcula_novo_limiar(limiar, velocidade, output)
            erro = erro_fun(targets[i],output)
            pesos = pesos_fun(pesos,tx, erro, entradas)
            # bias = bias_fun(bias, tx, erro)
            erros = erros + abs(erro)
            i=i+1
            if erro != 0:
                errou = True

        rodadas = r+1 # começa do 0, por isso soma +1
        if force == False:
            if errou == False:
                # ADICONAR CONDIÇÃO DE TESTAR MAIS UMA VEZ TODOS OS DADOS:
                # O PESO ATUALIZADO EM UMA DAS ÚLTIMAS ITERAÇÕES PODE ESTRAGAR A VALIDAÇÃO DE UM ITEM ANTERIOR NÃO VERIFICADO!!!
                i=0
                for entradas in lista_entradas: # procura por algum erro
                    net = net_fun(entradas, pesos, bias) # net entra 1 "linha" de dados por vez para todas as entradas e pesos
                    output = funcao_fun(net, limiar)
                    erro = erro_fun(targets[i],output)
                    i=i+1
                    if erro != 0:
                        errou = True
                        break
                    
                if errou == False:
                    break  
        else:
            if p > numIt:
                break
            p=p+1

    if printar == True:  
        print("pesos: ", pesos)
        print("bias:", bias)
        print("rodadas:", rodadas)
    
    return pesos, bias, rodadas, limiar


