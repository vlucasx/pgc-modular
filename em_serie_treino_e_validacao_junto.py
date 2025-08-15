from manipula_arquivos.importa_config import *
from auxiliar.auxiliar import *
import pandas as pd

qte_entradas = 784 # 28x28 = 784
pesos_iniciais = []

# pesos_iniciais = gera_pesos_aleatorios("balacobaco", qte_entradas)
for i in range(qte_entradas):
    pesos_iniciais.append(0)


# Lê todas as configs do CSV
path_configs_csv = "configs.csv"

df = pd.read_csv(path_configs_csv)
if "id" not in df.columns:
    print("inserindo coluna ID pois ainda não existe")
    df.insert(0, "id", range(1, len(df) + 1))  # insere na posição 0, tornando primeira coluna

# Salva o CSV de volta
df.to_csv(path_configs_csv, index=False)

# Itera por cada treino (uma linha do CSV)
for num_treino, row in df.iterrows():
    treino_id = id

    # Extrair parâmetros
    treino_id = row['id']
    bias_inicial = row['bias_inicial']
    limiar_inicial = row['limiar_inicial']
    tx = row['tx']
    velocidade = row['velocidade']
    max_rodadas = int(row['max_rodadas'])
    printar = bool(row['printar'])
    desloc_fun = row['desloc_fun']
    tipo_fun = row['tipo_fun']  # sigmoide, degrau, identidade
    qte_itens_treinar_ou_testar = int(row['qte_itens_treinar_ou_testar'])
    qte_exemplos_treino = int(row['qte_exemplos_treino'])
    qte_exemplos_teste = int(row['qte_exemplos_teste'])
    plotar = bool(row['plotar'])
    caminho_windows = row['caminho_windows']
    caminho_linux = row['caminho_linux']

    # Linha compacta de status (também útil para nome de arquivo depois)
    nome_arquivo = (
        f"treino{treino_id}_"
        f"EPC{max_rodadas}"
        f"_QTR{qte_exemplos_treino}"
        f"_QTE{qte_exemplos_teste}"
        f"_DF{desloc_fun}"
        f"_TX{tx}"
        f"_VEL{velocidade}"
    )

    # Print informativo antes de começar
    print(f"\n[{nome_arquivo}] Iniciando treino {treino_id}: "
          f"{max_rodadas} epocas, "
          f"{qte_exemplos_treino} treino, {qte_exemplos_teste} teste, "
          f"desloc={desloc_fun}, tx={tx}, vel={velocidade}")



    treina_testa_gera_relat(nome_arquivo,treino_id,pesos_iniciais,bias_inicial,limiar_inicial,tx,velocidade,max_rodadas,printar,desloc_fun,tipo_fun,qte_itens_treinar_ou_testar,qte_exemplos_treino,qte_exemplos_teste,plotar,caminho_windows,caminho_linux)