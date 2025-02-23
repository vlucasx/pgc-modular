net = X1W1+X2W2+...+XnWn + b
b = b + tx * erro
Wn = Wn + tx * erro * Xn
f(net) = se net >= limiar, output=0, se não, output=1 (0 ou 1)
erro = target - output (0 ou 1 ou -1)
ponto de corte em Xn = (limiar - b)/Wn = (1-b)/Wn


repetir:
    1) net
    2) f(net)
    3) erro
    4) update peso
    5) update bias
