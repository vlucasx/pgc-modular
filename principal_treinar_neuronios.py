from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from perceptron_mk1.manipula_arquivos_mk1 import *

qte_entradas = 784 # 28x28 = 784
bias_inicial = 0
limiar_inicial = 5
limiar = limiar_inicial

tx = 0.01
velocidade = 0.001
max_rodadas = 200
printar = False
desloc_fun = False

qte_itens_treinar = 10
qte_exemplos = 100
# ------------
qte_neuronios = qte_itens_treinar


erros_neuronios = []
lista_de_lista_exemplos_numeros = cria_lista_de_exemplos_de_numeros(qte_itens_treinar, qte_exemplos) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]

for neuronio in range(qte_neuronios):
    pesos, bias, limiar_final = extrair_parametros_arquivo("relatorios_treino/relatorio_treino_e_validacao_"+str(neuronio)+".txt") # neuronio do 0  
    erros = 0
    lista_do_numero = 0
    
    targets_treinamento = []
    lista_entradas_treinamento = []
    for lista_exemplos_numeros in lista_de_lista_exemplos_numeros: # para cada lista de exemplos de numeros, ex: ['2'1,'2'2,'2'3]´

        for exemplo_numero in lista_exemplos_numeros: # para cada numero de exemplo na lista de numeros, ex: '2'1
            entrada = imagem_para_array_normalizado(exemplo_numero)            
            lista_entradas_treinamento.append(entrada)

            if neuronio == lista_do_numero:
                targets_treinamento.append(1)
            else:
                targets_treinamento.append(0)

        lista_do_numero = lista_do_numero+1

    lista_entradas_validacao = lista_entradas_treinamento
    targets_validacao = targets_treinamento
    relatorio = principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun)
    salva_arquivo("relatorios_treino/relatorio_treino_e_validacao_"+str(neuronio)+".txt", relatorio)





# -------------
    


 
#  ¨%@#%#$%%#%#%
    
    # TESTAR OS NEURONIOS TREINADOS INDIVIDUALMENTE: TESTAR COM A PROPRIA IMAGEM USADA NO TREINO E DEPOIS COM OUTRAS
    # APLICAR O MÉTODO "MISTURADO" DA VALIDAÇÃO TAMBÉM NO TREINO PARA ENRIQUECER O TREINAMENTO 


