from manipula_arquivos.importa_config import *
from auxiliar.auxiliar import *
import copy

qte_entradas = 784 # 28x28 = 784
pesos_iniciais = []

# pesos_iniciais = gera_pesos_aleatorios("balacobaco", qte_entradas)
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
qte_itens_treinar_ou_testar = config['qte_itens_treinar']
qte_exemplos_treino = config['qte_exemplos_treino'] # até 5000
qte_exemplos_teste = config['qte_exemplos_teste']
plotar = config['plotar']
caminho_windows = config['caminho_arquivos_windows']
caminho_linux = config['caminho_arquivos_linux']




treina_testa_gera_relat(pesos_iniciais,bias_inicial,limiar_inicial,tx,velocidade,max_rodadas,printar,desloc_fun,tipo_fun,qte_itens_treinar_ou_testar,qte_exemplos_treino,qte_exemplos_teste,plotar,caminho_windows,caminho_linux)