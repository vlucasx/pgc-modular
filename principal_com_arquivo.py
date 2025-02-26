from funcoes_gerais.treinar import *
from funcoes_gerais.executa_rede import *
from manipula_arquivos.csv_para_df_para_csv import *
from manipula_arquivos.df_para_vetor_para_df import *
from resultados.conta_erros import *
from gera_relatorios.resultado_treinamento import *

df = csv_df('arquivos/teste_aleatorio.csv', False)


# parâmetros
lista_entradas = df_para_vetor_de_vetores(df[['x', 'y']], False)
targets = df_para_vetor(df[['saida']],False)
pesos = [0,0]
bias = 1
tx = 0.1
limiar = 1
max_rodadas = 100
printar = False

pesos_finais, bias_final,rodadas=treinar(lista_entradas, targets, pesos, bias, tx, limiar, max_rodadas, False)
erros_treino = conta_erros(lista_entradas, pesos_finais,  bias_final, 1, targets, False)
tx_acerto_treino = taxa_acerto(lista_entradas, erros_treino)
gerar_relatorio(pesos_finais, bias_final, rodadas, erros_treino, tx_acerto_treino, 'saida_validacao')

# reorganizar o código nesse arquivo tentando deixar mais limpo
# talvez tentar chegar em 1 arquivo com UM comando para treinar uma rede com arquivos, 
# que se declara parâmetros e retorna um arquivo de relatório
# fazer o mesmo com uma rede que se treina com dados no próprio código (principal manual 2.0)

# depois dos relatórios bem gerados, gerar os arquivos de visualização:
    # curva de aprendizado (curva de erro)
    # pontos e/ou retas que definiem as regiões de classificação do neurônio

# depois finalmente avaliar o uso da função do professor (talvez no lugar do bias? do limiar?)