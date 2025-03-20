

def calcula_novo_limiar(limiar, velocidade, saida_anterior):
        
    # Threshold update (Intrinsic Plasticity equation - Eq. 19 from the paper)
    novo_limiar = (velocidade * saida_anterior + limiar) / (velocidade + 1)
    print("novo limiar de ativação = velocidade de deslocamento    *   Saída anterior +  limiar / (velocidade de deslocamento + 1)")
    print("novo limiar de ativação =             "+str(velocidade)+"             *          "+str(saida_anterior)+"       + "+str(limiar)+" /               ("+str(velocidade)+" + 1)" +" = "+ str(novo_limiar))
    print("")
  
    return novo_limiar


