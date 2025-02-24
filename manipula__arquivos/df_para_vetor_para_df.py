import pandas as pd


def df_para_vetor_de_vetores(df, imprimir):
    vetor = df.values.tolist()
    # transforma vetor de vetores: [[0],[0],[1],[1]] em vetor de numeros: [0, 0, 1, 1]  
    for linha in vetor:
        if imprimir == True:
            print(linha)

    return vetor

def df_para_vetor(df, imprimir):
    vetor = df.values.tolist()
    # transforma vetor de vetores: [[0],[0],[1],[1]] em vetor de numeros: [0, 0, 1, 1]
    vetorNovo = []
  
    for linha in vetor:
        vetorNovo.append(linha[0])
        if imprimir == True:
            print(linha)

    return vetorNovo

def vetor_para_df(vetor, imprimir):
    df = pd.DataFrame(vetor)
    if imprimir == True:
        print(df)
        
    return df