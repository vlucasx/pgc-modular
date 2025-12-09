import yaml
import platform

def carregar_config_yaml(caminho):
    with open(caminho, 'r', encoding='utf-8') as file:
        return yaml.safe_load(file)
    

def detectar_sistema_operacional():
    so = platform.system() # Windows, Linux, Darwin
    return so

def escolher_caminho_por_so(so, caminho_windows, caminho_linux):
    if so == "Windows":
        caminho_arquivos_final = caminho_windows
        # print("Rodando em Windows")
    else:
        if so == "Linux":
            caminho_arquivos_final = caminho_linux
            # print("Rodando em Linux")
        else:
            print("não configurado para o SO", so)

    return caminho_arquivos_final

