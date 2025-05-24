from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from perceptron_mk1.manipula_arquivos_mk1 import *
    
# Configuração
tipo_fun = 'degrau' # opções: sigmoide, degrau, identidade
# desloc_fun = False
qte_itens_testar = 2
qte_exemplos_teste = 1  # mesmo tamanho do treino para comparar
qte_neuronios = qte_itens_testar
printar = False
desloc_fun = True
total_exemplos = qte_itens_testar * qte_exemplos_teste
plotar = False


erros_neuronios = []
lista_de_lista_caminho_exemplos_numeros = cria_lista_de_exemplos_de_numeros(qte_itens_testar, qte_exemplos_teste, 'train') # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]

neuronios = cria_neuronios(qte_neuronios)
for neuronio in neuronios:
    neuronio['pesos'], neuronio['bias'], neuronio['limiar'] = extrair_parametros_arquivo("relatorios_treino/junto_pesos_bias_limiar_neuronio_"+str(neuronio['numero_neuronio'])+".txt") # neuronio do 0  

erros_por_numero = []

numero_sendo_treinado = 0
erros = 0

for lista_caminho_exemplos_numeros in lista_de_lista_caminho_exemplos_numeros: # para cada lista de exemplos de numeros, ex: [['1'1,'1'2,'1'3],['2'1,'2'2,'2'3]]´

    for caminho_exemplo_numero in lista_caminho_exemplos_numeros: # para cada numero de exemplo na lista de numeros, ex: '2'1
        exemplo_numero = imagem_para_array_normalizado(caminho_exemplo_numero)

        errou = False
        for neuronio in neuronios:
            if numero_sendo_treinado == neuronio['numero_neuronio']:
                target = 1
            else:
                target = 0
            
            net = net_fun(exemplo_numero, neuronio['pesos'], neuronio['bias']) # net entra 1 "linha" de dados por vez para todas as entradas e pesos
            output = escolhe_fun_ativacao(net, neuronio['limiar'], tipo_fun) # limiar é o mesmo que deslocamento dependendo da função de ativação
            erro = erro_fun(target,output)
            erro_abs = abs(erro)
            print("")
            print("testanto neuronio:", neuronio['numero_neuronio'], "para o numero", numero_sendo_treinado)
            print('net:', net, '| target:', target, '| output:', output)
            # print('output neuronio',str(neuronio['numero_neuronio']),'para o numero',numero_sendo_treinado,':',str(output))

            if erro != 0:
                errou = True

        if errou == True:
            erros = erros+1

    erros_por_numero.append(erros)
    erros = 0
    numero_sendo_treinado = numero_sendo_treinado+1



for i in range(qte_itens_testar):

    percentual_erro = (erros_por_numero[i] * 100.0) / qte_exemplos_teste
    print('Erros para o número',str(i),":",erros_por_numero[i],'| qte exemplos de teste:',str(qte_exemplos_teste),'| Porcentagem de erros:', percentual_erro)


erros_totais = 0
for erros in erros_por_numero:
    erros_totais = erros_totais+erros


percentual_erro = (erros_totais * 100.0) / (qte_exemplos_teste*qte_itens_testar)
print("Taxa de erros geral:", percentual_erro)


# # Resultados
# acertos = total_exemplos - erros
# percentual_acerto = (acertos * 100.0) / total_exemplos

# print("\n======= RESULTADOS DO TESTE =======")
# print("Total de exemplos de teste:", total_exemplos)
# print("Total de acertos:", acertos)
# print("Total de erros:", erros)
# print("Acurácia: {:.2f}%".format(percentual_acerto))