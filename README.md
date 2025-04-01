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

---

## Como usar:

Use os arquivos principal_manual ou no principal_com_arquivo. Só vão se diferenciar na 'lista_entradas' e no 'targets'.
No arquivo principal_manual ou no principal_com_arquivo, popule os seguintes parâmetros e depois execute o código:

### parâmetros - principal_com_arquivo:
'# carrega arquivo'
df = csv_df('caminho_do_arquivo.csv', False): sempre em csv, o arquivo deve conter uma ou mais colunas com dados e uma coluna com os targets

'# parâmetros'
lista_entradas = df_para_vetor_de_vetores(df[['coluna1', 'coluna2', 'coluna3']], False) #quantas colunas quiser
targets = df_para_vetor(df[['targets']],False) # apenas UMA coluna de target, afinal cada linha de colunas de entrada é um input de um neurônio, e cada target na mesma linha é o output esperado para aquelas entradas!
pesos = [0,0,0]: a quantidade de pesos é sempre igual à quantidade de entradas do neurônio!
bias = 0: valor pequeno?
tx = 0.1: valor menor ainda
limiar = 1: valor pequeno?
max_rodadas = 100
porcentagem_validacao = 95: porcentagem dos dados da lista_entradas que serão usados na validação. Com 100%, não vai sobrar dado de treinamento
disponível! Com 0%, não vai ter dado de validação disponível!
printar = True

#### parâmetros exemplo 1 (principal_com_arquivo)
'# carrega arquivo'
df = csv_df('arquivos/iris_2_setosa_versicolor.csv', False)

'# parâmetros'
lista_entradas = df_para_vetor_de_vetores(df[['sepal_width', 'petal_length']], False)
targets = df_para_vetor(df[['tipo']],False)
pesos = [1,-1]
bias = 1
tx = 0.1
limiar = 1
max_rodadas = 100
porcentagem_validacao = 100
printar = False


### parâmetros - principal_manual:
lista_entradas = [[vetor de vetores]]: [[dado1]] ou [[dado1],[dado2],[dado3]] ou [[dado1,dado2],[dado3,dado4],[dado5,dado6]] ou [[dado1, dado2, dado3], [dado4,dado5,dado6],[dado7,dado8,dado9]] etc
targets = [0,0,0,0,0,1,1,1]: sempre um vetor apenas de **números** 0 ou 1! De tamanho sempre igual ao comprimento da lista de entradas!
pesos = [0]: a quantidade de pesos é sempre igual à quantidade de entradas do neurônio!
bias = 0: valor pequeno?
tx = 0.1: valor menor ainda
limiar = 1: valor pequeno?
max_rodadas = 100
porcentagem_validacao = 95: porcentagem dos dados da lista_entradas que serão usados na validação. Com 100%, não vai sobrar dado de treinamento
disponível! Com 0%, não vai ter dado de validação disponível!
printar = True

#### parâmetros exemplo 1 (principal_manual)
lista_entradas = [[0],[1],[2],[3],[4],[5],[6],[7],[8],[9],[10],[11],[11],[11],[11],[11],[11],[11],[12],[12],[13]]
targets = [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
pesos = [0]
bias = 0
tx = 0.1
limiar = 1
max_rodadas = 100
porcentagem_validacao = 95
printar = True

#### parâmetros exemplo 2 (principal_manual)
lista_entradas = [[0,0],[0,1],[1,0],[1,1]]
targets = [0,0,0,1]
pesos = [0]
bias = 0
tx = 0.1
limiar = 1
max_rodadas = 100
porcentagem_validacao = 95
printar = True


---

# Plasticidade intrínseca
Substitui o bias como função de deslocamento

## Shift deve ser limitado entre 0 e 1 (definido pela equação?)

    novo_limiar = (velocidade * saida_anterior + limiar) / (velocidade + 1)

Comportamento da equação:
1. Se limiar anterior e saída anterior = 1, novo limiar continua = 1
2. Se limiar anterior = 1 e Output anterior < 1, então novo Limiar < 1
3. Se limiar anterior e saída anterior = 0, novo limiar = 0
4. Se limiar anterior = 0 e saída anterior > 0, novo limiar > 0 

Resumo do comportamento:
Para limiar > 0: limiar anterior = 0 e saída anterior > 0 
Para limiar < 1: limiar anterior = 1 e output anterior < 1


# Dados importantes:
SEM BIAS, entradas = 0 não altera a rede, pois os pesos não mudarão.
bias é capaz de alterar a saída da rede mesmo com entradas = 0

b = b + tx * erro
O bias pode se alterar sempre que o erro for diferente de 0. Se erro = 0, não tem porque mudar o bias!

Wn = Wn + tx * erro * Xn
f(net) = se net >= limiar, output=0, se não, output=1 (0 ou 1)
erro = target - output (0 ou 1 ou -1)

1) Ao usar PLASTICIDADE INTRÍNSECA, iniciar a função de ativação EM 0 (com
deslocamento S = 0)
2) Plasticidade intrínseca substitui o bias, NÃO usar bias com ela
3) Use dados normalizados (a verificar problemas de não usar)
