from PIL import Image
import numpy as np

from PIL import Image
import numpy as np

def imagem_para_array_normalizado(caminho_imagem):
    # Abre a imagem e converte para escala de cinza
    img = Image.open(caminho_imagem).convert('L')
    
    # Redimensiona para 28x28 (caso não esteja nesse tamanho)
    img = img.resize((28, 28))
    
    # Converte para numpy array
    img_array = np.array(img)
    
    # Normaliza para o intervalo [0, 1], onde 0 = branco, 1 = preto
    norm_array = (255 - img_array) / 255.0
    
    # Achata o array para 1D com 784 valores (28x28)
    norm_array_flat = norm_array.flatten()
    
    return norm_array_flat


def array_para_imagem(array, dimensao, caminho_saida):
    largura, altura = dimensao

    if len(array) != largura * altura:
        raise ValueError("O tamanho do array não corresponde à dimensão fornecida.")
    
    # Converte o array para numpy array e depois para matriz 2D
    matriz = np.array(array).reshape((altura, largura))

    # Garante que os valores estão entre 0 e 1
    matriz = np.clip(matriz, 0, 1)

    # Converte para escala de cinza: 1 -> preto (0), 0 -> branco (255)
    imagem_array = (1 - matriz) * 255

    # Cria imagem em modo 'L' (escala de cinza)
    imagem = Image.fromarray(imagem_array.astype(np.uint8), mode='L')
    
    imagem.save(caminho_saida)
    print(f"Imagem salva em: {caminho_saida}")

# Exemplo:
# array_binario_para_imagem(array_exemplo, (28, 28), 'imagem_reconstruida.png')
