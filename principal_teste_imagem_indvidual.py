from funcoes_gerais.executa_rede import *
from perceptron_mk1.manipula_arquivos_mk1 import *
from perceptron_mk1.converte_imagem import *

qte_neuronios = 10

caminho_imagem = 'numero.png'
entrada = imagem_para_array_normalizado(caminho_imagem)
tipo_fun = 'degrau' # opções: sigmoide, degrau, identidade
resultados = []
for neuronio in range(qte_neuronios):
    pesos, bias, limiar_final = extrair_parametros_arquivo("relatorios_treino/separado_relatorio_treino_e_validacao_"+str(neuronio)+".txt") # neuronio do 0  
    output = executa_rede(entrada, pesos, bias, limiar_final, False, tipo_fun)
    print("output:", output)
    resultados.append(output)



posicao = 0
max = 0
pos_max = 0
for i in resultados:
    if i == 1:
        print("Esse é o número "+str(posicao))
    
    if i > max:
        max = i
        pos_max = posicao

    posicao = posicao+1


print("esse é o numero mais provável:", pos_max)


