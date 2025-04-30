from funcoes_gerais.funcoes import *
from funcoes_gerais.plasticidade_intrinseca import *

def treinar(lista_entradas, targets, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun, tipo_fun):
    force= False
    numIt = 4
    p=0
    erro = 0
    for r in range(max_rodadas):
        erros = 0
        i=0
        errou = False
        # print("")
        # print('====== RODADA:', r+1)
        for entradas in lista_entradas:
            net = net_fun(entradas, pesos, bias) # net entra 1 "linha" de dados por vez para todas as entradas e pesos
            output = escolhe_fun_ativacao(net, limiar, tipo_fun) # limiar é o mesmo que deslocamento dependendo da função de ativação
            erro = erro_fun(targets[i],output)
            pesos = pesos_fun(pesos,tx, erro, entradas)
            erros = erros + abs(erro)
            
            if desloc_fun == True:
                limiar = calcula_novo_limiar(limiar, velocidade, output)
            else:
                bias = bias_fun(bias, tx, erro)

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


