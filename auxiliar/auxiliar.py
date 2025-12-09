from executa_neuronio.rodar_neuronio import *
from perceptron_mk1.funcoes_multiplos_neuronios.cria_e_manipula_neuronios import *
from manipula_arquivos.salva_arquivo import *
from funcoes_gerais.executa_rede import *
from perceptron_mk1.converte_imagem import *
from perceptron_mk1.manipula_arquivos_mk1 import *
import copy
from manipula_arquivos.importa_config import *
from manipula_arquivos.salva_arquivo import *
import os
import pandas as pd


def salvar_resultado_completo_csv(
    caminho_arquivo,
    treino_numero,
    max_rodadas,
    qte_exemplos_treino,
    qte_exemplos_teste,
    desloc_fun,
    tx,
    velocidade,
    erro_minimo_treino,
    melhor_epoca_treino,
    erro_teste_na_epoca_do_erro_min_treino,
    erro_minimo_teste,
    melhor_epoca_teste,
    erro_treino_na_epoca
):
    # Garante que o diretório existe
    os.makedirs(os.path.dirname(caminho_arquivo), exist_ok=True)

    # Nome do treino para identificar a linha
    nome_treino = (
        f"treino{treino_numero}_"
        f"EPC{max_rodadas}_"
        f"QTR{qte_exemplos_treino}_"
        f"QTE{qte_exemplos_teste}_"
        f"DF{desloc_fun}_"
        f"TX{tx}_"
        f"VEL{velocidade}"
    )

    # Cabeçalho das colunas
    cabecalho = [
        "nome_treino",
        "erro_minimo_treino", "melhor_epoca_treino", "erro_teste_na_epoca_do_erro_min_treino",
        "erro_minimo_teste", "melhor_epoca_teste", "erro_treino_na_epoca"
    ]

    # Função auxiliar para formatar números com vírgula decimal
    def formata_numero(n):
        if isinstance(n, float):
            return str(n).replace('.', ',')
        return str(n)

    # Dados da linha (com vírgulas nos decimais)
    dados = [
        nome_treino,
        formata_numero(erro_minimo_treino),
        formata_numero(melhor_epoca_treino),
        formata_numero(erro_teste_na_epoca_do_erro_min_treino),
        formata_numero(erro_minimo_teste),
        formata_numero(melhor_epoca_teste),
        formata_numero(erro_treino_na_epoca)
    ]

    # Salva (append no arquivo)
    escrever_csv_com_lock(caminho_arquivo, cabecalho, dados)

    # Print enxuto para o console
    # print(
    #     f"{nome_treino}: "
    #     f"TRAIN[min_err={formata_numero(erro_minimo_treino)}%_ep{melhor_epoca_treino} | "
    #     f"test_train_min={formata_numero(erro_teste_na_epoca_do_erro_min_treino)}%] || "
    #     f"TEST[min_err={formata_numero(erro_minimo_teste)}%_ep{melhor_epoca_teste} | "
    #     f"train_test_min={formata_numero(erro_treino_na_epoca)}%]"
    # )



def treina_ou_testa_rede(treino_ou_teste, atualiza_parametros_ultima_rodada, epoca, max_rodadas, qte_exemplos, qte_itens_treinar_ou_testar, lista_ex_numeros_labeled_shuffled, neuronios, lista_erros_por_tipo_numero_por_epoca_inicial, lista_erros_numero_epoca, lista_porc_erros_epoca, tx, velocidade, printar, desloc_fun, tipo_fun):

    if treino_ou_teste == 'treino':
        atualiza_variaveis = True
        if(printar == True):
            print("Rodada de treino")

    if treino_ou_teste == 'teste':
        atualiza_variaveis = False
        if(printar == True):        
            print("Rodada de teste")

    lista_erros_por_tipo_numero_por_epoca = lista_erros_por_tipo_numero_por_epoca_inicial.copy()
    if(printar == True):
        print("Rodada:", epoca,"de" , max_rodadas,"     qte exemplos:", qte_exemplos)

    if atualiza_parametros_ultima_rodada == False:
        if max_rodadas - epoca == 1:
            atualiza_variaveis = False
            print("ultima rodada, nao atualiza parametros")

    for ex_num_labeled_shuffled in lista_ex_numeros_labeled_shuffled:
        numero_sendo_treinado = ex_num_labeled_shuffled[0]
        exemplo_numero = ex_num_labeled_shuffled[1]
        neuronios, rede_errou = treinar_varios_neuronios(neuronios, atualiza_variaveis, exemplo_numero, numero_sendo_treinado, tx, velocidade, printar, desloc_fun, tipo_fun)
        if rede_errou == True: # se a rede errou:
            lista_erros_por_tipo_numero_por_epoca[numero_sendo_treinado] = lista_erros_por_tipo_numero_por_epoca[numero_sendo_treinado]+1 # então o tipo de numero da vez acumula mais um erro

    # ========= resultados ======================
    lista_erros_numero_epoca.append(lista_erros_por_tipo_numero_por_epoca)
    i=0
    erros_totais_epoca = 0
    for erro_numero_sendo_treinado in lista_erros_por_tipo_numero_por_epoca:
        porc_erros = (100*erro_numero_sendo_treinado)/(qte_exemplos)
        if(printar == True):        
            print("erros para o numero "+str(i)+":", erro_numero_sendo_treinado, " porc erros:", str(porc_erros)+"%")
        erros_totais_epoca = erros_totais_epoca+erro_numero_sendo_treinado
        i=i+1

    porc_erros_epoca = (100*erros_totais_epoca)/(qte_exemplos*qte_itens_treinar_ou_testar)
    if(printar == True):        
        print("porc erros epoca "+treino_ou_teste+":", str(porc_erros_epoca)+"%")
        print("")
    lista_porc_erros_epoca.append(porc_erros_epoca)
    return lista_porc_erros_epoca


def treina_testa_gera_relat(nome_arquivo,treino_id,pesos_iniciais,bias_inicial,limiar_inicial,tx,velocidade,max_rodadas,printar,desloc_fun,tipo_fun,qte_itens_treinar_ou_testar,qte_exemplos_treino,qte_exemplos_teste,plotar,caminho_windows,caminho_linux):

    so = detectar_sistema_operacional()
    caminho_arquivos_final = escolher_caminho_por_so(so, caminho_windows, caminho_linux)
    qte_neuronios = qte_itens_treinar_ou_testar
    neuronios = cria_neuronios(qte_neuronios)
    neuronios = inicia_neuronios(neuronios, limiar_inicial, pesos_iniciais, bias_inicial)


    # variáves de treino
    treino_lista_de_lista_caminho_exemplos_numeros = cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_treinar_ou_testar, qte_exemplos_treino, 'treino', caminho_arquivos_final) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]
    treino_lista_ex_numeros_labeled_shuffled = cria_lista_de_exemplos_de_numeros_com_label_shuffled(treino_lista_de_lista_caminho_exemplos_numeros)
    treino_lista_erros_numero_epoca = []
    treino_lista_porc_erros_epoca = []
    treino_lista_erros_por_tipo_numero_por_epoca_inicial = []

    # variáves de teste
    teste_lista_de_lista_caminho_exemplos_numeros = cria_lista_de_caminhos_exemplos_de_numeros(qte_itens_treinar_ou_testar, qte_exemplos_teste, 'teste', caminho_arquivos_final) # lista de listas de exemplos de numeros [['0'1,'0'2,'0'3,],['2'1,'2'2,'2'3],['3'1,'3'2,'3'3]...]
    teste_lista_ex_numeros_labeled_shuffled = cria_lista_de_exemplos_de_numeros_com_label_shuffled(teste_lista_de_lista_caminho_exemplos_numeros)
    teste_lista_erros_numero_epoca = []
    teste_lista_porc_erros_epoca = []
    teste_lista_erros_por_tipo_numero_por_epoca_inicial = []

    melhores_parametros_teste_neuronios = neuronios
    erro_minimo_teste = 100
    erro_minimo_treino = 100
    erro_treino_na_epoca = 100
    erro_teste_na_epoca = 100
    melhor_epoca_teste = 0


    for i in range(qte_itens_treinar_ou_testar):
        treino_lista_erros_por_tipo_numero_por_epoca_inicial.append(0)
        teste_lista_erros_por_tipo_numero_por_epoca_inicial.append(0)

    atualiza_parametros_ultima_rodada = True

    for epoca in range(max_rodadas):
        treino_lista_porc_erros_epoca = treina_ou_testa_rede('treino', atualiza_parametros_ultima_rodada, epoca, max_rodadas, qte_exemplos_treino, qte_itens_treinar_ou_testar, treino_lista_ex_numeros_labeled_shuffled, neuronios, treino_lista_erros_por_tipo_numero_por_epoca_inicial, treino_lista_erros_numero_epoca, treino_lista_porc_erros_epoca, tx, velocidade, printar, desloc_fun, tipo_fun)
        # print('300 ésimo peso do 1o neuronio após treino:', neuronios[0]['pesos'][300])

        teste_lista_porc_erros_epoca = treina_ou_testa_rede('teste', atualiza_parametros_ultima_rodada, epoca, max_rodadas, qte_exemplos_teste, qte_itens_treinar_ou_testar, teste_lista_ex_numeros_labeled_shuffled, neuronios, teste_lista_erros_por_tipo_numero_por_epoca_inicial, teste_lista_erros_numero_epoca, teste_lista_porc_erros_epoca, tx, velocidade, printar, desloc_fun, tipo_fun)
        # print('300 ésimo peso do 1o neuronio após teste:', neuronios[0]['pesos'][300])
        
        # pega o valor e a época do erro mínimo do TESTE (é o que vale):
        if teste_lista_porc_erros_epoca[-1] < erro_minimo_teste: # pega o ultimo item e compara com o erro minimo atual
            erro_minimo_teste = teste_lista_porc_erros_epoca[-1]
            erro_treino_na_epoca = treino_lista_porc_erros_epoca[-1]
            melhores_parametros_teste_neuronios = copy.deepcopy(neuronios)
            melhor_epoca_teste = epoca
            
        if(printar == True):
            print('erro minimo teste atual:', str(erro_minimo_teste)+"%", "| melhor época atual:", melhor_epoca_teste)
            print('erro do treino na época de erro mínimo no teste:', str(erro_treino_na_epoca)+"%", "| melhor época global:", str(melhor_epoca_teste))

        # pega o valor e a época do erro mínimo do TREINO (para fins informativos):
        if treino_lista_porc_erros_epoca[-1] < erro_minimo_treino: # pega o ultimo item e compara com o erro minimo atual
            erro_minimo_treino = treino_lista_porc_erros_epoca[-1]
            erro_teste_na_epoca = teste_lista_porc_erros_epoca[-1]
            melhor_epoca_treino = epoca

    # só informativo (treino)
    # print("")
    # print("------------------------------------------")
    # print('erro minimo treino global:', str(erro_minimo_treino)+"%", "| melhor época treino global:", melhor_epoca_treino)
    # print('erro do teste na época de erro mínimo de treino global:', str(erro_teste_na_epoca)+"%", "| elhor época treino global:", str(melhor_epoca_treino))
    # print("------------------------------------------")

    # # esse é o que vale: TESTE
    # print("")
    # print('================ É O QUE VALE ======================')
    # print('erro minimo teste global:', str(erro_minimo_teste)+"%", "| melhor época global:", melhor_epoca_teste)
    # print('erro do treino na época de erro mínimo de teste global:', str(erro_treino_na_epoca)+"%", "| melhor época global:", str(melhor_epoca_teste))
    # print("---------------------------------------------------------------------------------------------------------------------")


    plota_curva_erros_uma_ou_duas_listas(treino_lista_porc_erros_epoca,teste_lista_porc_erros_epoca,"Treino e Teste - Porcentagem de erros por época",salvar=True,caminho_arquivo=f"novo_resultados_treino/graficos/{nome_arquivo}.png")
    janela = 10
    treino_media_movel_lista_porc_erros_epoca = media_movel(treino_lista_porc_erros_epoca, janela)
    teste_media_movel_lista_porc_erros_epoca = media_movel(teste_lista_porc_erros_epoca, janela)

    plota_curva_erros_uma_ou_duas_listas(treino_media_movel_lista_porc_erros_epoca,teste_media_movel_lista_porc_erros_epoca, titulo=f"Média Móvel janela {janela}: porcentagem de erros por época - treino e teste",salvar=True,caminho_arquivo=f"novo_resultados_treino/media_movel/{nome_arquivo}_media_mvl.png")


    # salva os parâmetros com o mínimo de erros no teste:
    # for neuronio in melhores_parametros_teste_neuronios:
    #     relatorio = ''
    #     relatorio = relatorio+'Resultados neuronio '+str(neuronio['numero_neuronio'])+':\n'
    #     pesos = ','.join(str(x) for x in neuronio['pesos'].tolist())
    #     relatorio = relatorio+'pesos:'+pesos+'\n'
    #     relatorio = relatorio+'bias:'+str(neuronio['bias'])+'\n'
    #     relatorio = relatorio+'limiar final:'+str(neuronio['limiar'])+'\n'
    #     salva_arquivo("hiperparametros/junto_pesos_bias_limiar_neuronio_"+str(neuronio['numero_neuronio'])+".txt", relatorio)
        
    
    salvar_resultado_completo_csv(
    "novo_resultados_treino/resultados.csv",
    treino_id,
    max_rodadas,
    qte_exemplos_treino,
    qte_exemplos_teste,
    desloc_fun,
    tx,
    velocidade,
    erro_minimo_treino,
    melhor_epoca_treino,
    erro_teste_na_epoca,
    erro_minimo_teste,
    melhor_epoca_teste,
    erro_treino_na_epoca)

    return erro_minimo_teste


def encapsula_treino_teste_relat(row):
    pesos_iniciais = row["pesos_iniciais"]
    treino_id = id
    # Extrair parâmetros
    treino_id = row['id']
    bias_inicial = row['bias_inicial']
    limiar_inicial = row['limiar_inicial']
    tx = row['tx']
    velocidade = row['velocidade']
    max_rodadas = int(row['max_rodadas'])
    printar = bool(row['printar'])
    desloc_fun = row['desloc_fun']
    tipo_fun = row['tipo_fun']  # sigmoide, degrau, identidade
    qte_itens_treinar_ou_testar = int(row['qte_itens_treinar_ou_testar'])
    qte_exemplos_treino = int(row['qte_exemplos_treino'])
    qte_exemplos_teste = int(row['qte_exemplos_teste'])
    plotar = bool(row['plotar'])
    caminho_windows = row['caminho_windows']
    caminho_linux = row['caminho_linux']

    # Linha compacta de status (também útil para nome de arquivo depois)
    nome_arquivo = (
        f"treino{treino_id}_"
        f"EPC{max_rodadas}"
        f"_QTR{qte_exemplos_treino}"
        f"_QTE{qte_exemplos_teste}"
        f"_DF{desloc_fun}"
        f"_TX{tx}"
        f"_VEL{velocidade}"
    )



    # 2. Verificação em uma única linha
    df = pd.read_csv("novo_resultados_treino/resultados.csv")
    valor_encontrado = df["nome_treino"].isin([nome_arquivo]).any()

    # 3. Resultado
    if valor_encontrado:
        print(f"{nome_arquivo} já realizado.")
        
    else:
        # Print informativo antes de começar
        print(f"Iniciando treino {treino_id}: "
            f"{max_rodadas} epocas, "
            f"{qte_exemplos_treino} treino, {qte_exemplos_teste} teste, "
            f"desloc={desloc_fun}, tx={tx}, vel={velocidade} [{nome_arquivo}]")

        erro_minimo_teste = treina_testa_gera_relat(nome_arquivo,treino_id,pesos_iniciais,bias_inicial,limiar_inicial,tx,velocidade,max_rodadas,printar,desloc_fun,tipo_fun,qte_itens_treinar_ou_testar,qte_exemplos_treino,qte_exemplos_teste,plotar,caminho_windows,caminho_linux)
        print("")
        print(f"Treino Finalizado {treino_id}: "
            f"{max_rodadas} epocas, "
            f"{qte_exemplos_treino} treino, {qte_exemplos_teste} teste, "
            f"desloc={desloc_fun}, tx={tx}, vel={velocidade}, [{nome_arquivo}] erro mínimo teste:",f"{erro_minimo_teste:.2f}"+"%")