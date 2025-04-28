from PIL import Image
import numpy as np

def imagem_para_array_binario(caminho_imagem):
    # Abre a imagem e converte para escala de cinza
    img = Image.open(caminho_imagem).convert('L')
    
    # Redimensiona para 20x20 (caso não esteja nesse tamanho)
    img = img.resize((20, 20))
    
    # Converte para numpy array
    img_array = np.array(img)
    
    # Converte para valores binários: 0 (branco), 1 (preto)
    # Aqui consideramos pixels com valor abaixo de 128 como pretos
    bin_array = (img_array < 128).astype(int)
    
    # Achata o array para 1D com 400 valores
    bin_array_flat = bin_array.flatten()
    
    return bin_array_flat

def array_binario_para_imagem(array, dimensao, caminho_saida):
    largura, altura = dimensao

    if len(array) != largura * altura:
        raise ValueError("O tamanho do array não corresponde à dimensão fornecida.")
    
    # Converte o array em um numpy array e depois em matriz 2D
    matriz = np.array(array).reshape((altura, largura))

    # Converte valores binários para escala de cinza: 0 -> 255 (branco), 1 -> 0 (preto)
    imagem_array = (1 - matriz) * 255  # Inverte os valores e escala

    # Cria imagem em modo 'L' (escala de cinza)
    imagem = Image.fromarray(imagem_array.astype(np.uint8), mode='L')
    
    imagem.save(caminho_saida)
    print(f"Imagem salva em: {caminho_saida}")

# Exemplo:
# array_binario_para_imagem(array_exemplo, (20, 20), 'imagem_reconstruida.png')
