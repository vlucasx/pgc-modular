from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from perceptron_mk1.manipula_arquivos_mk1 import *
from manipula_arquivos.importa_config import *

from auxiliar.auxiliar import *
import copy

qte_entradas = 784 # 28x28 = 784
pesos_iniciais = []

pesos_iniciais = gera_pesos_aleatorios("girafa", qte_entradas)
# for i in range(qte_entradas):
#     pesos_iniciais.append(0)

config = carregar_config_yaml('config.yaml')
bias_inicial = config['bias_inicial']
limiar_inicial = config['limiar_inicial']
tx = config['tx']
velocidade = config['velocidade']
max_rodadas = config['max_rodadas']
printar = config['printar']
desloc_fun = config['desloc_fun']
tipo_fun = config['tipo_fun'] # opções: sigmoide, degrau, identidade
qte_itens_treinar_ou_testar = config['qte_itens_treinar']
qte_exemplos_treino = config['qte_exemplos_treino'] # até 5000
qte_exemplos_teste = config['qte_exemplos_teste']
plotar = config['plotar']
caminho_windows = config['caminho_arquivos_windows']
caminho_linux = config['caminho_arquivos_linux']

so = detectar_sistema_operacional()
caminho_arquivos_final = escolher_caminho_por_so(so, caminho_windows, caminho_linux)
qte_neuronios = qte_itens_treinar_ou_testar
neuronios = cria_neuronios(qte_neuronios)
neuronios = inicia_neuronios(neuronios, limiar_inicial, pesos_iniciais, bias_inicial)


# variáves de treino
treino_lista_de_lista_caminho_exemplos_numeros = cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_treinar_ou_testar, qte_exemplos_treino, 'treino', caminho_arquivos_final) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]
treino_lista_ex_numeros_labeled_shuffled = cria_lista_de_exemplos_de_numeros_com_label_shuffled(treino_lista_de_lista_caminho_exemplos_numeros)
treino_lista_erros_numero_epoca = []
treino_lista_porc_erros_epoca = []
treino_lista_erros_por_tipo_numero_por_epoca_inicial = []

# variáves de teste
teste_lista_de_lista_caminho_exemplos_numeros = cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_treinar_ou_testar, qte_exemplos_teste, 'teste', caminho_arquivos_final) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]
teste_lista_ex_numeros_labeled_shuffled = cria_lista_de_exemplos_de_numeros_com_label_shuffled(teste_lista_de_lista_caminho_exemplos_numeros)
teste_lista_erros_numero_epoca = []
teste_lista_porc_erros_epoca = []
teste_lista_erros_por_tipo_numero_por_epoca_inicial = []

melhores_parametros_teste_neuronios = neuronios
erro_minimo_teste = 100
erro_minimo_treino = 100
erro_treino_na_epoca = 100
erro_teste_na_epoca = 100
melhor_epoca = 0


for i in range(qte_itens_treinar_ou_testar):
    treino_lista_erros_por_tipo_numero_por_epoca_inicial.append(0)
    teste_lista_erros_por_tipo_numero_por_epoca_inicial.append(0)

atualiza_parametros_ultima_rodada = True

for epoca in range(max_rodadas):
    treino_lista_porc_erros_epoca = treina_ou_testa_rede('treino', atualiza_parametros_ultima_rodada, epoca, max_rodadas, qte_exemplos_treino, qte_itens_treinar_ou_testar, treino_lista_ex_numeros_labeled_shuffled, neuronios, treino_lista_erros_por_tipo_numero_por_epoca_inicial, treino_lista_erros_numero_epoca, treino_lista_porc_erros_epoca, tx, velocidade, printar, desloc_fun, tipo_fun)
    print('300 ésimo peso do 1o neuronio após treino:', neuronios[0]['pesos'][300])

    teste_lista_porc_erros_epoca = treina_ou_testa_rede('teste', atualiza_parametros_ultima_rodada, epoca, max_rodadas, qte_exemplos_teste, qte_itens_treinar_ou_testar, teste_lista_ex_numeros_labeled_shuffled, neuronios, teste_lista_erros_por_tipo_numero_por_epoca_inicial, teste_lista_erros_numero_epoca, teste_lista_porc_erros_epoca, tx, velocidade, printar, desloc_fun, tipo_fun)
    print('300 ésimo peso do 1o neuronio após teste:', neuronios[0]['pesos'][300])
    
    # pega o valor e a época do erro mínimo do TESTE (é o que vale):
    if teste_lista_porc_erros_epoca[-1] < erro_minimo_teste: # pega o ultimo item e compara com o erro minimo atual
        erro_minimo_teste = teste_lista_porc_erros_epoca[-1]
        erro_treino_na_epoca = treino_lista_porc_erros_epoca[-1]
        melhores_parametros_teste_neuronios = copy.deepcopy(neuronios)
        melhor_epoca = epoca

    print('erro minimo teste atual:', str(erro_minimo_teste)+"%", "| melhor época atual:", melhor_epoca)
    print('erro do treino na época de erro mínimo no teste:', str(erro_treino_na_epoca)+"%", "| melhor época global:", str(melhor_epoca))

    # pega o valor e a época do erro mínimo do TREINO (para fins informativos):
    if treino_lista_porc_erros_epoca[-1] < erro_minimo_treino: # pega o ultimo item e compara com o erro minimo atual
        erro_minimo_treino = treino_lista_porc_erros_epoca[-1]
        erro_teste_na_epoca = teste_lista_porc_erros_epoca[-1]
        melhor_epoca_treino = epoca

# só informativo (treino)
print("")
print("------------------------------------------")
print('erro minimo treino global:', str(erro_minimo_treino)+"%", "| melhor época treino global:", melhor_epoca_treino)
print('erro do teste na época de erro mínimo de treino global:', str(erro_teste_na_epoca)+"%", "| elhor época treino global:", str(melhor_epoca_treino))
print("------------------------------------------")

# esse é o que vale: TESTE
print("")
print('================ É O QUE VALE ======================')
print('erro minimo teste global:', str(erro_minimo_teste)+"%", "| melhor época global:", melhor_epoca)
print('erro do treino na época de erro mínimo de teste global:', str(erro_treino_na_epoca)+"%", "| melhor época global:", str(melhor_epoca))
print("---------------------------------------------------------------------------------------------------------------------")


plota_curva_erros_uma_ou_duas_listas(treino_lista_porc_erros_epoca, titulo=f"Treino - Porcentagem de erros por época",salvar=False,caminho_arquivo=None)
plota_curva_erros_uma_ou_duas_listas(teste_lista_porc_erros_epoca, titulo=f"Treino - Porcentagem de erros por época",salvar=False,caminho_arquivo=None)
janela = 10
teste_media_movel_lista_porc_erros_epoca = media_movel(teste_lista_porc_erros_epoca, janela)
plota_curva_erros_uma_ou_duas_listas(teste_media_movel_lista_porc_erros_epoca, titulo=f"Média Móvel janela {janela}: porcentagem de erros por época",salvar=False,caminho_arquivo=None)


# salva os parâmetros com o mínimo de erros no teste:
for neuronio in melhores_parametros_teste_neuronios:
    relatorio = ''
    relatorio = relatorio+'Resultados neuronio '+str(neuronio['numero_neuronio'])+':\n'
    pesos = ','.join(str(x) for x in neuronio['pesos'].tolist())
    relatorio = relatorio+'pesos:'+pesos+'\n'
    relatorio = relatorio+'bias:'+str(neuronio['bias'])+'\n'
    relatorio = relatorio+'limiar final:'+str(neuronio['limiar'])+'\n'
    salva_arquivo("hiperparametros/junto_pesos_bias_limiar_neuronio_"+str(neuronio['numero_neuronio'])+".txt", relatorio)
    
