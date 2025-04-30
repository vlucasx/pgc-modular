import numpy as np
import math

def net_fun(entradas, pesos, bias):
    # net = X1W1+X2W2+...+XnWn + b
    # print('entradas:', entradas)
    # print('pesos:', pesos)
    # print('bias:', bias)
    resultado = np.sum(np.array(entradas) * np.array(pesos)) + bias
    return resultado

def bias_fun(bias, tx, erro):
    # b = b + tx * erro
    bias = bias + tx * erro
    return bias

def pesos_fun(pesos, tx, erro, entradas):
    # Wn = Wn + tx * erro * Xn
    pesos = (np.array(entradas) * tx * erro) + np.array(pesos)
    return pesos

def funcao_fun(net,limiar):
    # f(net) = output (0 ou 1)
    if net >= limiar:
        output = 1
    else:
        output = 0
    return output

def funcao_fun_identidade(net, desloc):
    # f(net) = output = net+desloc
    output = net + desloc
    return output


def funcao_fun_sigmoide(net, desloc):
    # t = "temperatura", regula a inclinação da curva
    # t arbitrário = 0.066
    # output = 1/(1+e^(-(net-desloc)/t))
    t = 0.066
    output = 1 / (1 + math.exp(((-net - desloc) / t)))
    return output

def escolhe_fun_ativacao(net, limiar, tipo_fun):
    desloc = limiar
    if tipo_fun == 'degrau':
        output = funcao_fun(net, limiar)
    elif tipo_fun == 'identidade':
        output = funcao_fun_identidade(net, desloc)
    elif tipo_fun == 'sigmoide':
        output = funcao_fun_sigmoide(net, desloc)    
    return output

def erro_fun(target, output, tipo_fun):
    # erro = target - output (0 ou 1 ou -1)

    if tipo_fun == 'degrau':
        erro = target - output
    else:
        # se a função de ativação for contínua, adiciona uma tolerância ao erro de 0.05
        if abs(target-output) < 0.05:
            erro = 0
        else:
            erro = target-output

    return erro

def pontos_corte_fun(limiar, bias, pesos):
    # ponto de corte em Xn = (limiar - b)/Wn = (1-b)/Wn
    pontos_de_corte = (limiar - bias) / np.array(pesos)
    return pontos_de_corte

def exemplo():
    print(net_fun([2,3],[4,5],5))
    print(bias_fun(1.5,0.1,-1))
    print(pesos_fun([1,2,3], 0.1, 1, [0,0,1]))
    print(funcao_fun(0.4,1))
    print(erro_fun(0,1,'degrau'))
    print(pontos_corte_fun(1,0.3,[1,2,3]))

# exemplo()