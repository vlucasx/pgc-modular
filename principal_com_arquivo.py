from manipula_arquivos.csv_para_df_para_csv import *
from manipula_arquivos.df_para_vetor_para_df import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *

# parâmetros
df = csv_df('arquivos/iris_2_setosa_versicolor.csv', False)
# df = csv_df('arquivos/teste_aleatorio.csv', False)

# lista_entradas = df_para_vetor_de_vetores(df[['sepal_width', 'petal_length', 'petal_width']], False)
lista_entradas = df_para_vetor_de_vetores(df[['sepal_width', 'petal_length']], False)
# lista_entradas = df_para_vetor_de_vetores(df[['x']], False)
targets = df_para_vetor(df[['saida']],False)
# pesos = [0,0,0]
pesos = [0,0]
# pesos = [0]
bias = 0
tx = 0.01
velocidade = 0.001
limiar = 0
max_rodadas = 1000
porcentagem_validacao = 20
printar = False
desloc_fun = False
tipo_fun = 'degrau' # opções: sigmoide, degrau, identidade
plotar = False

# separa dados em treinamento e validação:
lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao = separa_dados_treino_e_validacao(lista_entradas, targets, porcentagem_validacao)
relatorio = principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun, tipo_fun, plotar)
salva_arquivo("relatorio_treino_e_validacao.txt", relatorio)