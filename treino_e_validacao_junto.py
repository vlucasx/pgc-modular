from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from perceptron_mk1.manipula_arquivos_mk1 import *
from manipula_arquivos.importa_config import *

qte_entradas = 784 # 28x28 = 784
pesos_iniciais = []
for i in range(qte_entradas):
    pesos_iniciais.append(0)

config = carregar_config_yaml('config.yaml')
bias_inicial = config['bias_inicial']
limiar_inicial = config['limiar_inicial']
tx = config['tx']
velocidade = config['velocidade']
max_rodadas = config['max_rodadas']
printar = config['printar']
desloc_fun = config['desloc_fun']
tipo_fun = config['tipo_fun'] # opções: sigmoide, degrau, identidade
qte_itens_treinar = config['qte_itens_treinar']
qte_exemplos = config['qte_exemplos'] # até 5000
total_exemplos = qte_itens_treinar * qte_exemplos
plotar = config['plotar']
caminho_windows = config['caminho_arquivos_windows']
caminho_linux = config['caminho_arquivos_linux']

so = detectar_sistema_operacional()
caminho_arquivos_final = escolher_caminho_por_so(so, caminho_windows, caminho_linux)

# ------------
qte_neuronios = qte_itens_treinar
erros_neuronios = []
lista_de_lista_caminho_exemplos_numeros = cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_treinar, qte_exemplos, 'train', caminho_arquivos_final) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]

neuronios = cria_neuronios(qte_neuronios)
neuronios = inicia_neuronios(neuronios, limiar_inicial, pesos_iniciais, bias_inicial)


lista_ex_numeros_labeled_shuffled = cria_lista_de_exemplos_de_numeros_com_label_shuffled(lista_de_lista_caminho_exemplos_numeros)
lista_erros_por_tipo_numero_por_epoca_inicial = []

for i in range(qte_itens_treinar):
    lista_erros_por_tipo_numero_por_epoca_inicial.append(0)

atualiza_variaveis = True

lista_erros_numero_epoca = []
lista_porc_erros_epoca = []

# ================================= TREINA ========================================================

for epoca in range(max_rodadas):

    lista_erros_por_tipo_numero_por_epoca = lista_erros_por_tipo_numero_por_epoca_inicial.copy()
    print("Rodada:", epoca,"de" , max_rodadas,"     qte exemplos:", qte_exemplos)
    # if max_rodadas - epoca == 1:
    #     atualiza_variaveis = False
    #     print("ultima rodada, nao atualiza pesos")

    for ex_num_labeled_shuffled in lista_ex_numeros_labeled_shuffled:
        numero_sendo_treinado = ex_num_labeled_shuffled[0]
        exemplo_numero = ex_num_labeled_shuffled[1]
        neuronios, rede_errou = treinar_varios_neuronios(neuronios, atualiza_variaveis, exemplo_numero, numero_sendo_treinado, tx, velocidade, printar, desloc_fun, tipo_fun)
        if rede_errou == True: # se a rede errou:
            lista_erros_por_tipo_numero_por_epoca[numero_sendo_treinado] = lista_erros_por_tipo_numero_por_epoca[numero_sendo_treinado]+1 # então o tipo de numero da vez acumula mais um erro

    # ========= resultados ======================
    lista_erros_numero_epoca.append(lista_erros_por_tipo_numero_por_epoca)
    i=0
    erros_totais_epoca = 0
    for erro_numero_sendo_treinado in lista_erros_por_tipo_numero_por_epoca:
        porc_erros = (100*erro_numero_sendo_treinado)/(qte_exemplos)
        print("erros para o numero "+str(i)+":", erro_numero_sendo_treinado, " porc erros:", str(porc_erros)+"%")
        erros_totais_epoca = erros_totais_epoca+erro_numero_sendo_treinado
        i=i+1

    porc_erros_epoca = (100*erros_totais_epoca)/(qte_exemplos*qte_itens_treinar)
    print("porc erros epoca:", str(porc_erros_epoca)+"%")
    print("")
    lista_porc_erros_epoca.append(porc_erros_epoca)


plotar_curva_porc_de_erros(lista_porc_erros_epoca)

for neuronio in neuronios:
    relatorio = ''
    relatorio = relatorio+'Resultados neuronio '+str(neuronio['numero_neuronio'])+':\n'
    pesos = ','.join(str(x) for x in neuronio['pesos'].tolist())
    relatorio = relatorio+'pesos:'+pesos+'\n'
    relatorio = relatorio+'bias:'+str(neuronio['bias'])+'\n'
    relatorio = relatorio+'limiar final:'+str(neuronio['limiar'])+'\n'
    salva_arquivo("hiperparametros/junto_pesos_bias_limiar_neuronio_"+str(neuronio['numero_neuronio'])+".txt", relatorio)
    

# =========================================== TESTA ===================================================



qte_itens_testar = qte_itens_treinar
qte_exemplos_teste = qte_exemplos
erros_neuronios = []

lista_de_lista_caminho_exemplos_numeros = cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_testar, qte_exemplos_teste, 'test', caminho_arquivos_final) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]
neuronios = cria_neuronios(qte_neuronios)

for neuronio in neuronios:
    neuronio['pesos'], neuronio['bias'], neuronio['limiar'] = extrair_parametros_arquivo("hiperparametros/junto_pesos_bias_limiar_neuronio_"+str(neuronio['numero_neuronio'])+".txt") # neuronio do 0  

atualiza_variaveis = False

# ============================================

lista_ex_numeros_labeled_shuffled = cria_lista_de_exemplos_de_numeros_com_label_shuffled(lista_de_lista_caminho_exemplos_numeros)
lista_erros_por_tipo_numero_por_epoca_inicial = []

for i in range(qte_itens_testar):
    lista_erros_por_tipo_numero_por_epoca_inicial.append(0)


lista_erros_por_tipo_numero_por_epoca = lista_erros_por_tipo_numero_por_epoca_inicial.copy()
for ex_num_labeled_shuffled in lista_ex_numeros_labeled_shuffled:
    numero_sendo_treinado = ex_num_labeled_shuffled[0]
    exemplo_numero = ex_num_labeled_shuffled[1]
    _, rede_errou = treinar_varios_neuronios(neuronios, atualiza_variaveis, exemplo_numero, numero_sendo_treinado, 0, 0, printar, desloc_fun, tipo_fun)
    if rede_errou == True: # se a rede errou:
        lista_erros_por_tipo_numero_por_epoca[numero_sendo_treinado] = lista_erros_por_tipo_numero_por_epoca[numero_sendo_treinado]+1 # então o tipo de numero da vez acumula mais um erro


# ========= resultados ======================
i=0
erros_totais_epoca = 0
for erro_numero_sendo_treinado in lista_erros_por_tipo_numero_por_epoca:
    porc_erros = (100*erro_numero_sendo_treinado)/(qte_exemplos_teste)
    print("erros para o numero "+str(i)+":", erro_numero_sendo_treinado, " porc erros:", str(porc_erros)+"%")
    erros_totais_epoca = erros_totais_epoca+erro_numero_sendo_treinado
    i=i+1

porc_erros_epoca = (100*erros_totais_epoca)/(qte_exemplos_teste*qte_itens_testar)
print("porc erros epoca:", str(porc_erros_epoca)+"%")
print("")
