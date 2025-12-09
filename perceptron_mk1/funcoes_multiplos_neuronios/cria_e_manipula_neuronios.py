def cria_neuronios(qte_neuronios):
    neuronios = []
    for i in range(qte_neuronios):
        neuronios.append({
            "numero_neuronio": i,
            "pesos": [],
            "bias": [],
            "limiar": []
        })

    return neuronios


def inicia_neuronios(neuronios, limiar_inicial, pesos_iniciais, bias_inicial):
    i=0
    for neuronio in neuronios:
        neuronio['pesos'] = pesos_iniciais
        neuronio['bias'] = bias_inicial
        neuronio['limiar'] = limiar_inicial
        i=i+1

    return neuronios

def imprime_neuronios(neuronios):
    for neuronio in neuronios:
        print('numero_neuronio:',neuronio['numero_neuronio'])
        print('pesos:',neuronio['pesos'])
        print('bias:',neuronio['bias'])
        print('limiar:',neuronio['limiar'])
        print("")

def imprime_1_neuronio(neuronio):
        print('numero_neuronio:',neuronio['numero_neuronio'])
        print('pesos:',neuronio['pesos'])
        print('bias:',neuronio['bias'])
        print('limiar:',neuronio['limiar'])
        print("")

# Exemplo de uso:
# bias_inicial = 0
# limiar_inicial = 0
# pesos_iniciais = [0,0]
# qte_neuronios = 9

# neuronios = cria_neuronios(qte_neuronios)
# neuronios = inicia_neuronios(neuronios, limiar_inicial, pesos_iniciais, bias_inicial)
# imprime_neuronios(neuronios)