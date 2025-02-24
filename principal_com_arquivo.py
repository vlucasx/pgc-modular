from funcoes_gerais.treinar import *
from funcoes_gerais.executa_rede import *
from funcoes_gerais.validar import *
from manipula__arquivos.csv_para_df_para_csv import *
from manipula__arquivos.df_para_vetor_para_df import *

df = csv_df('arquivos/iris_2_setosa_versicolor.csv', False)


# parâmetros
lista_entradas = df_para_vetor_de_vetores(df[['sepal_width', 'petal_length']], False)
targets = df_para_vetor(df[['tipo']],False)
pesos = [-1,2.123]
bias = 1
tx = 0.1
limiar = 1
max_rodadas = 100
printar = True

saida=treinar(lista_entradas, targets, pesos, bias, tx, limiar, max_rodadas, printar)
# entrada, pesos, bias, limiar, printar
# executa_rede([7], [0.3], -0.8999999999999999, 1, True)
# entrada, pesos, bias, limiar, target, printar
# validar([18], [0.3],  -0.899999, 1, 1, printar)
