import portalocker
import time
import csv
import os

def salva_arquivo(nome_arquivo, string):
    with open(nome_arquivo, "w") as arquivo:
        arquivo.write(string)

def escrever_csv_com_lock(caminho_arquivo, cabecalho, dados):
    """
    Escreve uma linha CSV em 'caminho_arquivo' de forma segura usando lock.
    Se o arquivo não existir, escreve o cabeçalho antes da linha.
    """
    with open(caminho_arquivo, "a", newline="") as f:
        # print(f"Tentando pegar o lock em {caminho_arquivo}...")
        while True:
            try:
                portalocker.lock(f, portalocker.LOCK_EX | portalocker.LOCK_NB)
                break
            except portalocker.exceptions.LockException:
                time.sleep(0.1)

        # print("Lock adquirido!")

        writer = csv.writer(f)
        # Se o arquivo estiver vazio, escreve o cabeçalho
        if os.path.getsize(caminho_arquivo) == 0:
            writer.writerow(cabecalho)
        writer.writerow(dados)
        f.flush()

        # print("Linha CSV escrita, liberando lock...")
        portalocker.unlock(f)

    # print("Feito!")

# Exemplo de uso
# cabecalho = ["nome_treino", "erro_minimo", "melhor_epoca"]
# dados = ["treino1", 0.12, 5]

# escrever_csv_com_lock("saida_compartilhada.csv", cabecalho, dados)