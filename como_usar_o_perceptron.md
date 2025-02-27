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
