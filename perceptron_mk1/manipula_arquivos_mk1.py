from pathlib import Path
import random
from perceptron_mk1.converte_imagem import *


def listar_arquivos(pasta, limite):
    arquivos = list(Path(pasta).glob('*'))
    arquivos = [arq for arq in arquivos if arq.is_file()]
    if limite:
        arquivos = arquivos[:limite]
    return arquivos

def extrair_parametros_arquivo(caminho_arquivo):
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        linhas = arquivo.readlines()

    pesos = []
    bias = None
    limiar_final = None

    for linha in linhas:
        linha = linha.strip()
        if linha.startswith("pesos:"):
            valores = linha.replace("pesos:", "").split(",")
            pesos = [float(v) for v in valores]
        elif linha.startswith("bias:"):
            bias = float(linha.replace("bias:", ""))
        elif linha.startswith("limiar final:"):
            limiar_final = float(linha.replace("limiar final:", ""))

    return pesos, bias, limiar_final

def cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_treinar, qte_exemplos, treino_ou_teste, caminho_arquivos_final):
    lista_numeros = []
    train_or_test = ''
    if treino_ou_teste == 'treino':
        train_or_test = 'train'
    elif treino_ou_teste == 'teste':
        train_or_test = 'test'

    # print('treino_ou_teste:', treino_ou_teste, '- pegando', qte_exemplos,"exemplos dos números de 0 a",qte_itens_treinar)
    for i in range(qte_itens_treinar):
        # print('pegando', qte_exemplos,"exemplos do número",i)
        pasta = Path(caminho_arquivos_final+str(train_or_test)+"/"+str(i))
        exemplos_numero = listar_arquivos(pasta, limite=qte_exemplos)
        lista_numeros.append(exemplos_numero)
    
    return lista_numeros


# exemplo:
# pesos, bias, limiar_final = extrair_parametros_arquivo('hiperparametros/relatorio_treino_e_validacao_0.txt')


def cria_lista_de_exemplos_de_numeros_com_label_shuffled(lista_de_lista_caminho_exemplos_numeros):
    numero_sendo_treinado = 0
    lista_exemplos_numeros = []    
    for lista_caminho_exemplos_numeros in lista_de_lista_caminho_exemplos_numeros: # (tipo de numero). para cada lista de exemplos de numeros, ex: [['1'1,'1'2,'1'3],['2'1,'2'2,'2'3]]´
        # print("Lista de exemplos do numero", numero_sendo_treinado,":")
        for caminho_exemplo_numero in lista_caminho_exemplos_numeros: # (exemplo de tipo de numero). para cada numero de exemplo na lista de numeros, ex: '2'1
            # print("         ",exemplo_sendo_treinado, "exemplo sendo treinado do numero", numero_sendo_treinado)
            ex_numero_tipo_numero = []
            exemplo_numero = imagem_para_array_normalizado(caminho_exemplo_numero)
            # cria um vetor de vetores do tipo [[tipo_numero_1,ex_numero_1], [tipo_numero_2,ex_numero_2],...,[tipo_numero_2,ex_numero_1],[tipo_numero_2,ex_numero_2],...]:
            ex_numero_tipo_numero.append(numero_sendo_treinado)
            ex_numero_tipo_numero.append(exemplo_numero)
            lista_exemplos_numeros.append(ex_numero_tipo_numero)

        numero_sendo_treinado = numero_sendo_treinado+1

    random.seed('semente')
    random.shuffle(lista_exemplos_numeros)
    return lista_exemplos_numeros


def gera_pesos_aleatorios(seed, size, low=-1, high=1):
  random.seed(seed)
  return [random.uniform(low, high) for _ in range(size)]

# seed_value = "balacobaco"
# vector_size = 10
# weights = generate_random_weights(seed_value, vector_size)

# print(f"Vetor de pesos aleatórios com a seed {seed_value}:")
# print(weights)