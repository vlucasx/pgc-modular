def salva_arquivo(nome_arquivo, string):
    with open(nome_arquivo, "w") as arquivo:
        arquivo.write(string)