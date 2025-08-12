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
qte_exemplos = config['qte_exemplos_treino'] # até 5000
total_exemplos = qte_itens_treinar * qte_exemplos
plotar = config['plotar']
caminho_windows = config['caminho_arquivos_windows']
caminho_linux = config['caminho_arquivos_linux']

so = detectar_sistema_operacional()
caminho_arquivos_final = escolher_caminho_por_so(so, caminho_windows, caminho_linux)

# ------------
qte_neuronios = qte_itens_treinar
erros_neuronios = []
lista_de_lista_caminho_exemplos_numeros = cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_treinar, qte_exemplos, 'treino', caminho_arquivos_final) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]

for neuronio in range(qte_neuronios):
    erros = 0
    lista_do_numero = 0
    
    targets_treinamento = []
    lista_entradas_treinamento = []
    for lista_exemplos_numeros in lista_de_lista_caminho_exemplos_numeros: # para cada lista de exemplos de numeros, ex: ['2'1,'2'2,'2'3]´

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
    relatorio = principal_treinar(lista_entradas_treinamento, targets_treinamento, lista_entradas_validacao, targets_validacao, pesos_iniciais, bias_inicial, tx, limiar_inicial, velocidade, max_rodadas, printar, desloc_fun, tipo_fun, plotar)
    salva_arquivo("hiperparametros/separado_relatorio_treino_e_validacao_"+str(neuronio)+".txt", relatorio)
