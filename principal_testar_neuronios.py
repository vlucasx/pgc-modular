from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from resultados.conta_erros import *
from perceptron_mk1.manipula_arquivos_mk1 import *

printar = False

# ------------------------------------

qte_exemplos = 5
qte_itens_treinar = 10

qte_validacao = qte_exemplos * qte_itens_treinar 
targets_validacao = []

lista_numeros = cria_lista_de_exemplos_de_numeros(qte_itens_treinar, qte_exemplos)
numero_sendo_classificado=0
vetor_imagem = []


for exemplos_nros in lista_numeros: # lista_numeros = lista de conjuntos de numeros, lista de 0s, 1s, 2s, 3s... exemplos_nros = conjuntos de numero 0, 1, 2, 3...
    for numero in exemplos_nros: # numero = exemplos dos numeros em si: tipos de 0, tipos de 1, tipos de 2, tipos de 3...
        vetor_imagem.append(imagem_para_array_normalizado(numero)) # cria um vetor com vários tipos de um mesmo número

    pesos, bias, limiar_final = extrair_parametros_arquivo("relatorios_treino/relatorio_treino_e_validacao_"+str(numero_sendo_classificado)+".txt") # neuronio do 0
    # Exibir resultados
    print("Pesos:", pesos)
    print("Bias:", bias)
    print("Limiar Final:", limiar_final)    
    lista_entradas_treinamento = vetor_imagem
    lista_entradas_validacao = vetor_imagem
    
    # erros validação:
    erros_validacao = conta_erros(lista_entradas_validacao, targets_validacao, pesos, bias, limiar_final, printar)
    tx_acerto_validacao = taxa_acerto(lista_entradas_validacao, erros_validacao)
    numero_sendo_classificado = numero_sendo_classificado+1
    vetor_imagem = []



# output = executa_rede(vetor_imagem, pesos, bias, limiar, printar)
# print(output)
