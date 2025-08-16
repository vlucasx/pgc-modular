import multiprocessing
import os
import time

def executar_tarefas_assincronas(argumentos, funcao):
    """
    Gerencia a execução de tarefas em paralelo de forma assíncrona.

    Args:
        argumentos (list): Lista de valores para a função.
        funcao (callable): A função a ser executada.

    Returns:
        list: Uma lista com os resultados na ordem em que foram concluídos.
    """
    num_nucleos = multiprocessing.cpu_count()
    print(f"Número de núcleos da CPU detectados: {num_nucleos}\n")
    
    with multiprocessing.Pool(processes=num_nucleos) as pool:
        # Envia as tarefas e armazena os objetos de resultado assíncrono
        resultados_async = [pool.apply_async(funcao, (arg,)) for arg in argumentos]
        
        resultados_finais = []
        for resultado_obj in resultados_async:
            resultado = resultado_obj.get()
            resultados_finais.append(resultado)
            # print(f"Resultado obtido: {resultado}\n")
            
    return resultados_finais


from manipula_arquivos.importa_config import *
from auxiliar.auxiliar import *
import pandas as pd


def main():
    # Função principal que organiza a execução do programa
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
    df["pesos_iniciais"] = [pesos_iniciais] * len(df)


    # Itera por cada treino (uma linha do CSV)

    print("--- Execução Paralela e Assíncrona ---")
    inicio_paralelo = time.time()

    argumentos = [r.to_dict() for _, r in df.iterrows()]
    resultados_paralelos = executar_tarefas_assincronas(argumentos, encapsula_treino_teste_relat)            
    # encapsula_treino_teste_relat(row)
    fim_paralelo = time.time()
    # print(f"Resultados Paralelos: {resultados_paralelos}")
    print(f"Tempo total (Paralelo): {fim_paralelo - inicio_paralelo:.2f} segundos")
    
    print("\n" + "-"*40)
    
    # print("\n--- Execução Sequencial (para comparação) ---")
    # inicio_sequencial = time.time()
    # resultados_sequenciais = [encapsula_treino_teste_relat(arg) for arg in argumentos]
    # fim_sequencial = time.time()
    # print(f"Resultados Sequenciais: {resultados_sequenciais}")
    # print(f"Tempo total (Sequencial): {fim_sequencial - inicio_sequencial:.2f} segundos")

if __name__ == "__main__":
    main()