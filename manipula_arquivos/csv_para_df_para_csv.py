import pandas as pd
def csv_df(nome_arquivo, imprimir):
    df = pd.read_csv(nome_arquivo)
    if imprimir == True:
        print(df.head())

    return df

def df_csv(df, nome_arquivo):
    df.to_csv(nome_arquivo, index=False)