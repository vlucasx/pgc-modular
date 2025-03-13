from funcoes_gerais.treinar import *
from funcoes_gerais.executa_rede import *
from manipula_arquivos.csv_para_df_para_csv import *
from manipula_arquivos.df_para_vetor_para_df import *
from resultados.conta_erros import *
from gera_relatorios.resultado_treinamento import *
from resultados.calcular_metricas import *
from manipula_arquivos.separa_dados_treino_e_validacao import *
from manipula_arquivos.salva_arquivo import *

# carrega arquivo
df = csv_df('arquivos/iris_2_setosa_versicolor.csv', False)

# parâmetros
lista_entradas = df_para_vetor_de_vetores(df[['sepal_width','petal_length']], False)
targets = df_para_vetor(df[['tipo']],False)
pesos = [1,1]
bias = 1
tx = 0.1
limiar = 1
max_rodadas = 300
porcentagem_validacao = 20
printar = False

# separa dados em treinamento e validação:
lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao = separa_dados_treino_e_validacao(lista_entradas, targets, porcentagem_validacao)


# treinamento:
pesos_finais, bias_final,rodadas=treinar(lista_entradas_treinamento, targets_treinamento, pesos, bias, tx, limiar, max_rodadas, False)
# cálculo de métricas e validação:
erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao=calcular_metricas(lista_entradas,lista_entradas_validacao,pesos_finais,bias_final,limiar,targets,targets_validacao,printar)
# gerar relatório:
relatorio = gerar_relatorio(pesos_finais, bias_final, rodadas, erros_treino, tx_acerto_treino, erros_validacao, tx_acerto_validacao)
salva_arquivo("relatorio_treino_e_validacao.txt", relatorio)

# rever taxa de acerto do treinamento. Será que está tentando até o nº máximo de rodadas até o máximo estipulado?
# reorganizar o código nesse arquivo tentando deixar mais limpo
# talvez tentar chegar em 1 arquivo com UM comando para treinar uma rede com arquivos, 
# que se declara parâmetros e retorna um arquivo de relatório
# fazer o mesmo com uma rede que se treina com dados no próprio código (principal manual 2.0)

# depois dos relatórios bem gerados, gerar os arquivos de visualização:
    # curva de aprendizado (curva de erro)
    # pontos e/ou retas que definiem as regiões de classificação do neurônio

# depois finalmente avaliar o uso da função do professor (talvez no lugar do bias? do limiar?)  