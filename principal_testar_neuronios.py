from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from executa_neuronio.rodar_neuronio import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from resultados.conta_erros import *
from perceptron_mk1.manipula_arquivos_mk1 import *
from manipula_arquivos.importa_config import *

config = carregar_config_yaml('config.yaml')
qte_itens_validar = config['qte_itens_treinar']
qte_exemplos = config['qte_exemplos_teste']
qte_neuronios = qte_itens_validar
tipo_fun = config['tipo_fun'] # opções: sigmoide, degrau, identidade
caminho_windows = config['caminho_arquivos_windows']
caminho_linux = config['caminho_arquivos_linux']

so = detectar_sistema_operacional()
caminho_arquivos_final = escolher_caminho_por_so(so, caminho_windows, caminho_linux)
erros_neuronios = []
lista_de_lista_caminho_exemplos_numeros = cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_validar, qte_exemplos, 'teste', caminho_arquivos_final) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]

for neuronio in range(qte_neuronios):
    pesos, bias, limiar_final = extrair_parametros_arquivo("hiperparametros/separado_relatorio_treino_e_validacao_"+str(neuronio)+".txt") # neuronio do 0  
    erros = 0
    lista_do_numero = 0

    for lista_exemplos_numeros in lista_de_lista_caminho_exemplos_numeros: # para cada lista de exemplos de numeros, ex: ['2'1,'2'2,'2'3]´

        for exemplo_numero in lista_exemplos_numeros: # para cada numero de exemplo na lista de numeros, ex: '2'1
            entrada = imagem_para_array_normalizado(exemplo_numero)
            output = executa_rede(entrada, pesos, bias, limiar_final, False, tipo_fun)
            # print(output)

            if neuronio == lista_do_numero:
                target = 1
            else:
                target = 0
                
            erro = target - output
            if erro != 0:
                erros = erros+1
        
    
        lista_do_numero = lista_do_numero+1

    erros_neuronios.append(erros)
    erros = 0


num_comparacoes = qte_itens_validar * qte_exemplos
for i in range(len(erros_neuronios)):
    print('erros do neuronio '+str(i)+':'+str(erros_neuronios[i])+". Porcentagem acerto: "+str(100*(1-(erros_neuronios[i]/num_comparacoes)))+"%")