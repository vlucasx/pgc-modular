from pathlib import Path

def listar_arquivos(pasta, limite=None):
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

def cria_lista_de_exemplos_de_numeros(qte_itens_treinar, qte_exemplos,train_or_test):
    lista_numeros = []
    for i in range(qte_itens_treinar):
        print('pegando', qte_exemplos,"exemplos do número",i)
        # pasta = Path("/home/lusilvestre/Área de Trabalho/MINST_DATASET_PNG/"+str(train_or_test)+"/"+str(i))
        pasta = Path("C:/Users/Lucas/Desktop/MINST_DATASET_PNG/"+str(train_or_test)+"/"+str(i))
        exemplos_numero = listar_arquivos(pasta, limite=qte_exemplos)
        lista_numeros.append(exemplos_numero)
    
    return lista_numeros


# exemplo:
# pesos, bias, limiar_final = extrair_parametros_arquivo('relatorios_treino/relatorio_treino_e_validacao_0.txt')


