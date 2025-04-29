from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from perceptron_mk1.manipula_arquivos_mk1 import *

qte_entradas = 784 # 28x28 = 784
bias_inicial = 0
limiar_inicial = 5
pesos_iniciais = []

for i in range(qte_entradas):
    pesos_iniciais.append(0)

qte_neuronios = 2
neuronios = cria_neuronios(qte_neuronios)
neuronios = inicia_neuronios(neuronios, limiar_inicial, pesos_iniciais, bias_inicial)

tx = 0.01
velocidade = 0.001
max_rodadas = 200
printar = False
desloc_fun = True

lista_numeros = []

qte_exemplos = 20
qte_itens_treinar = 10
for i in range(qte_itens_treinar):
    print('pegando', qte_exemplos," exemplos do número",i)
    pasta = Path("C:/Users/Lucas/Desktop/MINST_DATASET_PNG/train/"+str(i))
    exemplos_numero = listar_arquivos(pasta, limite=qte_exemplos)
    lista_numeros.append(exemplos_numero)

numeros_relat=0
vetor_imagem = []
targets_treinamento = []

for i in range(len(lista_numeros[0])):
    targets_treinamento.append(1)

for exemplos_nros in lista_numeros: # lista_numeros = lista de conjuntos de numeros, lista de 0s, 1s, 2s, 3s... exemplos_nros = conjuntos de numero 0, 1, 2, 3...
    for numero in exemplos_nros: # numero = exemplos dos numeros em si: tipos de 0, tipos de 1, tipos de 2, tipos de 3...
        vetor_imagem.append(imagem_para_array_normalizado(numero)) # cria um vetor com vários tipos de um mesmo número

    j=0
    limiar = neuronios[j]['limiar']
    pesos = neuronios[j]['pesos']   
    bias = neuronios[j]['bias']
    lista_entradas_treinamento = vetor_imagem
    lista_entradas_validacao = vetor_imagem
    targets_validacao = targets_treinamento
    
    relatorio = principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun)
    salva_arquivo("relatorios_treino/relatorio_treino_e_validacao_"+str(numeros_relat)+".txt", relatorio)
    numeros_relat=numeros_relat+1
    j=j+1

    vetor_imagem = []




    


