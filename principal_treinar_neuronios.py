from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *

qte_entradas = 400
bias_inicial = 0
limiar_inicial = 5
pesos_iniciais = []

for i in range(qte_entradas):
    pesos_iniciais.append(0)

qte_neuronios = 2
neuronios = cria_neuronios(qte_neuronios)
neuronios = inicia_neuronios(neuronios, limiar_inicial, pesos_iniciais, bias_inicial)
# imprime_neuronios(neuronios)
# imprime_1_neuronio(neuronio)

tx = 0.01
velocidade = 0.001
max_rodadas = 200
printar = False
desloc_fun = True


i=0
limiar = neuronios[i]['limiar']
pesos = neuronios[i]['pesos']   
bias = neuronios[i]['bias']

vetor_imagem = [imagem_para_array_binario("imagens/C_20x20.png")] # tem que ser um vetor de vetor (um dentro do outro)

lista_entradas_treinamento = vetor_imagem
targets_treinamento = [1]
lista_entradas_validacao = vetor_imagem
targets_validacao = [1]
# print('tela1:', lista_entradas_treinamento)
# print('tela_target1:', targets_treinamento)

relatorio = principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos, bias, tx, limiar, velocidade, max_rodadas, printar, desloc_fun)
salva_arquivo("relatorio_treino_e_validacao_"+str('C')+".txt", relatorio)
i=i+1


# output = executa_rede(entrada, pesos, bias, limiar, printar)
# print(output)
