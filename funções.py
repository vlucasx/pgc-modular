import numpy as np

def net(entradas, pesos, bias):
    # net = X1W1+X2W2+...+XnWn + b
    resultado = np.sum(np.array(entradas) * np.array(pesos)) + bias
    return resultado

def bias(bias, tx, erro):
    # b = b + tx * erro
    bias = bias + tx * erro
    return bias

def pesos(pesos, tx, erro, entradas):
    # Wn = Wn + tx * erro * Xn
    pesos = (np.array(entradas) * tx * erro) + np.array(pesos)
    return pesos

def funcao(net,limiar):
    # f(net) = output (0 ou 1)
    if net >= limiar:
        output = 1
    else:
        output = 0
    return output

def erro(target, output):
    # erro = target - output (0 ou 1 ou -1)
    erro = target - output
    return erro

def pontos_corte(limiar, bias, pesos):
    # ponto de corte em Xn = (limiar - b)/Wn = (1-b)/Wn
    pontos_de_corte = (limiar - bias) / np.array(pesos)
    return pontos_de_corte

def exemplo():
    print(net([2,3],[4,5],5))
    print(bias(1.5,0.1,-1))
    print(pesos([1,2,3], 0.1, 1, [0,0,1]))
    print(funcao(0.4,1))
    print(erro(0,1))
    print(pontos_corte(1,0.3,[1,2,3]))

# exemplo()