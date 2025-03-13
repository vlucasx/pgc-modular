import numpy as np
def separa_dados_treino_e_validacao(lista_entradas, targets, porcentagem_validacao):
    # Embaralha os índices para dividir os dados aleatoriamente
    indices = np.random.permutation(len(lista_entradas))
    tamanho_validacao = int(len(lista_entradas) * porcentagem_validacao/100)
    
    # Divide os dados com base nos índices embaralhados
    indices_validacao = indices[:tamanho_validacao]
    indices_treinamento = indices[tamanho_validacao:]
    
    # Cria os conjuntos de treinamento e validação
    entradas_treinamento = [lista_entradas[i] for i in indices_treinamento]
    targets_treinamento = [targets[i] for i in indices_treinamento]
    
    entradas_validacao = [lista_entradas[i] for i in indices_validacao]
    targets_validacao = [targets[i] for i in indices_validacao]
    
    return entradas_treinamento, targets_treinamento, entradas_validacao, targets_validacao
