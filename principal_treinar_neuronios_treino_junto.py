from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from perceptron_mk1.manipula_arquivos_mk1 import *

qte_entradas = 784 # 28x28 = 784
bias_inicial = 0
limiar_inicial = 0
pesos_iniciais = []
for i in range(qte_entradas):
    pesos_iniciais.append(0)

tx = 0.01
velocidade = 0.001
max_rodadas = 1
printar = False
desloc_fun = False
tipo_fun = 'degrau' # opções: sigmoide, degrau, identidade
qte_itens_treinar = 2
qte_exemplos = 1 # até 5000
total_exemplos = qte_itens_treinar * qte_exemplos
plotar = False
# ------------
qte_neuronios = qte_itens_treinar
erros_neuronios = []
lista_de_lista_caminho_exemplos_numeros = cria_lista_de_exemplos_de_numeros(qte_itens_treinar, qte_exemplos, 'train') # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]

bias = bias_inicial
limiar = limiar_inicial
pesos = pesos_iniciais

neuronios = cria_neuronios(qte_neuronios)
neuronios = inicia_neuronios(neuronios, limiar_inicial, pesos_iniciais, bias_inicial)

erros_por_epoca = []
for epoca in range(max_rodadas):
    numero_sendo_treinado = 0
    erros = 0

    print("Rodada:", epoca)

    for lista_caminho_exemplos_numeros in lista_de_lista_caminho_exemplos_numeros: # para cada lista de exemplos de numeros, ex: [['1'1,'1'2,'1'3],['2'1,'2'2,'2'3]]´
        print(" Lista de exemplos do numero", numero_sendo_treinado,":")
        exemplo_sendo_treinado = 0
        for caminho_exemplo_numero in lista_caminho_exemplos_numeros: # para cada numero de exemplo na lista de numeros, ex: '2'1
            print("         ",exemplo_sendo_treinado, "exemplo sendo treinado do numero", numero_sendo_treinado)
            exemplo_numero = imagem_para_array_normalizado(caminho_exemplo_numero)
            errou = False

            for neuronio in neuronios:
                if numero_sendo_treinado == neuronio['numero_neuronio']:
                    target = 1
                else:
                    target = 0
                
                print("")
                print("        Treinando neuronio:", neuronio['numero_neuronio'],"para numero", numero_sendo_treinado,"ex ("+str(exemplo_sendo_treinado)+")")

                neuronio['pesos'], neuronio['bias'], neuronio['limiar'], erro = treinar_1_por_vez(exemplo_numero, target, neuronio['pesos'], neuronio['bias'], tx, neuronio['limiar'], velocidade, printar, desloc_fun, tipo_fun)

                if erro != 0:
                    errou = True

            if errou == True:
                erros = erros+1
        
            exemplo_sendo_treinado = exemplo_sendo_treinado+1

        print("")


        numero_sendo_treinado = numero_sendo_treinado+1

    erros_por_epoca.append(erros)
    percentual_erro = (erros * 100.0) / total_exemplos
    print('Erros na epoca', epoca,":",erros, '| Porcentagem de erros na epoca:', percentual_erro)


# =================== Rodada final sem atualização de pesos ==============================================


erros_finais_ultima_epoca = 0
numero_sendo_treinado = 0
erros = 0

print("")
print("Repetindo a ultima rodada:", epoca)

for lista_caminho_exemplos_numeros in lista_de_lista_caminho_exemplos_numeros: # para cada lista de exemplos de numeros, ex: [['1'1,'1'2,'1'3],['2'1,'2'2,'2'3]]´
    print(" Lista de exemplos do numero", numero_sendo_treinado,":")
    exemplo_sendo_treinado = 0
    for caminho_exemplo_numero in lista_caminho_exemplos_numeros: # para cada numero de exemplo na lista de numeros, ex: '2'1
        print("         ",exemplo_sendo_treinado, "exemplo sendo treinado do numero", numero_sendo_treinado)
        exemplo_numero = imagem_para_array_normalizado(caminho_exemplo_numero)
        errou = False

        for neuronio in neuronios:
            if numero_sendo_treinado == neuronio['numero_neuronio']:
                target = 1
            else:
                target = 0
            
            print("")
            print("        Treinando neuronio:", neuronio['numero_neuronio'],"para numero", numero_sendo_treinado,"ex ("+str(exemplo_sendo_treinado)+")")

            # apenas executa a rede, sem treinar: sem atualizar pesos, bias ou limiar, apenas retornando os erros
            _, _, _, erro = treinar_1_por_vez(exemplo_numero, target, neuronio['pesos'], neuronio['bias'], tx, neuronio['limiar'], velocidade, printar, desloc_fun, tipo_fun)

            if erro != 0:
                errou = True

        if errou == True:
            erros = erros+1
    
        exemplo_sendo_treinado = exemplo_sendo_treinado+1



    numero_sendo_treinado = numero_sendo_treinado+1

erros_finais_ultima_epoca = erros
percentual_erro = (erros * 100.0) / total_exemplos
print('Erros na epoca', epoca,", época final:",erros, '| Porcentagem de erros na epoca:', percentual_erro)






for neuronio in neuronios:
    relatorio = ''
    # print('Resultados neuronio ', neuronio['numero_neuronio'], ':')
    # print('pesos:', neuronio['pesos'])
    # print('bias:',neuronio['bias'])
    # print('limiar:', neuronio['limiar'])
    relatorio = relatorio+'Resultados neuronio '+str(neuronio['numero_neuronio'])+':\n'
    pesos = ','.join(str(x) for x in neuronio['pesos'].tolist())
    relatorio = relatorio+'pesos:'+pesos+'\n'
    relatorio = relatorio+'bias:'+str(neuronio['bias'])+'\n'
    relatorio = relatorio+'limiar final:'+str(neuronio['limiar'])+'\n'
    salva_arquivo("relatorios_treino/junto_pesos_bias_limiar_neuronio_"+str(neuronio['numero_neuronio'])+".txt", relatorio)
    

