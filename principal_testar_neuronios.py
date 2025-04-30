from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from resultados.conta_erros import *
from perceptron_mk1.manipula_arquivos_mk1 import *


qte_itens_validar = 10
qte_exemplos = 50
qte_neuronios = qte_itens_validar
tipo_fun = 'degrau' # opções: sigmoide, degrau, identidade

erros_neuronios = []
lista_de_lista_exemplos_numeros = cria_lista_de_exemplos_de_numeros(qte_itens_validar, qte_exemplos, 'test') # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]

for neuronio in range(qte_neuronios):
    pesos, bias, limiar_final = extrair_parametros_arquivo("relatorios_treino/relatorio_treino_e_validacao_"+str(neuronio)+".txt") # neuronio do 0  
    erros = 0
    lista_do_numero = 0

    for lista_exemplos_numeros in lista_de_lista_exemplos_numeros: # para cada lista de exemplos de numeros, ex: ['2'1,'2'2,'2'3]´

        for exemplo_numero in lista_exemplos_numeros: # para cada numero de exemplo na lista de numeros, ex: '2'1
            entrada = imagem_para_array_normalizado(exemplo_numero)
            output = executa_rede(entrada, pesos, bias, limiar_final, False, tipo_fun)
            print(output)

            if neuronio == lista_do_numero:
                target = 1
            else:
                target = 0
            print("target:",target)
            print("output:",output)
            erro = target - output
            if erro != 0:
                erros = erros+1
        
    
        lista_do_numero = lista_do_numero+1

    erros_neuronios.append(erros)
    erros = 0


num_comparacoes = qte_itens_validar * qte_exemplos
for i in range(len(erros_neuronios)):
    print('erros do neuronio '+str(i)+':'+str(erros_neuronios[i])+". Porcentagem acerto: "+str(100*(1-(erros_neuronios[i]/num_comparacoes)))+"%")