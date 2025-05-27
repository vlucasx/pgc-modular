from funcoes_gerais.funcoes import *
from funcoes_gerais.plasticidade_intrinseca import *

def treinar(lista_entradas, targets, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun, tipo_fun):
    force= False
    numIt = 4
    p=0
    erro = 0
    erros_por_rodada = []
    qte_entradas = len(lista_entradas)
    for r in range(max_rodadas):
        qte_erros = 0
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
                qte_erros = qte_erros+1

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
                    erros_por_rodada.append(qte_erros)
                    break  
        else:
            if p > numIt:
                erros_por_rodada.append(qte_erros)
                break
            p=p+1

        erros_por_rodada.append(qte_erros)

    if printar == True:  
        print("pesos: ", pesos)
        print("bias:", bias)
        print("rodadas:", rodadas)
     
    porc_erros_por_rodada = []
    for erro_rodada in erros_por_rodada:
        porc_erros_por_rodada.append(100*(erro_rodada/qte_entradas))
        
    return pesos, bias, rodadas, limiar, porc_erros_por_rodada


def treinar_1_por_vez(entradas, target, pesos, bias, tx, limiar, velocidade, printar, desloc_fun, tipo_fun):


    net = net_fun(entradas, pesos, bias) # net entra 1 "linha" de dados por vez para todas as entradas e pesos
    output = escolhe_fun_ativacao(net, limiar, tipo_fun) # limiar é o mesmo que deslocamento dependendo da função de ativação
    erro = erro_fun(target,output)
    pesos = pesos_fun(pesos,tx, erro, entradas)
    erro_abs = abs(erro)
    
    # print('             net:', net, '| target:', target, '| output:', output)

    if desloc_fun == True:
        limiar = calcula_novo_limiar(limiar, velocidade, output)
    else:
        bias = bias_fun(bias, tx, erro)


    if printar == True:  
        print("pesos: ", pesos)
        print("bias:", bias)
     

    return pesos, bias, limiar, erro_abs



def treinar_varios_neuronios(neuronios, atualiza_pesos, exemplo_numero, numero_sendo_treinado, tx, velocidade, printar, desloc_fun, tipo_fun):

    rede_errou = False
    
    for neuronio in neuronios:  # para cada neuronio
        if numero_sendo_treinado == neuronio['numero_neuronio']:
            target = 1
        else:
            target = 0

        if atualiza_pesos == True:
            neuronio['pesos'], neuronio['bias'], neuronio['limiar'], erro = treinar_1_por_vez(exemplo_numero, target, neuronio['pesos'], neuronio['bias'], tx, neuronio['limiar'], velocidade, printar, desloc_fun, tipo_fun)
        else:
            _, _, _, erro = treinar_1_por_vez(exemplo_numero, target, neuronio['pesos'], neuronio['bias'], tx, neuronio['limiar'], velocidade, printar, desloc_fun, tipo_fun)
        
        if erro != 0: # se o neuronio da vez errou:
            rede_errou = True # então a rede errou

    return neuronios, rede_errou