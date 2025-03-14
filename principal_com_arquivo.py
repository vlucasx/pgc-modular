from manipula_arquivos.csv_para_df_para_csv import *
from manipula_arquivos.df_para_vetor_para_df import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *

# parâmetros
df = csv_df('arquivos/teste_aleatorio.csv', False)
lista_entradas = df_para_vetor_de_vetores(df[['x']], False)
targets = df_para_vetor(df[['saida']],False)
pesos = [1,1]
bias = 1
tx = 0.1
limiar = 1
max_rodadas = 300
porcentagem_validacao = 20
printar = False

# separa dados em treinamento e validação:
lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao = separa_dados_treino_e_validacao(lista_entradas, targets, porcentagem_validacao)
relatorio = principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos, bias, tx, limiar, max_rodadas, printar)
salva_arquivo("relatorio_treino_e_validacao.txt", relatorio)

# rever taxa de acerto do treinamento. Será que está tentando até o nº máximo de rodadas até o máximo estipulado?
# depois dos relatórios bem gerados, gerar os arquivos de visualização:
    # curva de aprendizado (curva de erro)
    # pontos e/ou retas que definiem as regiões de classificação do neurônio

# depois finalmente avaliar o uso da função do professor (talvez no lugar do bias? do limiar?)  
    # criar um gráfico de deslocamento da posição da curva que divide as regiões de classificação do neurônio
        # a fim de comparar visualmente a velocidade da função do professor vs método convencional