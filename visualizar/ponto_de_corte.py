
def calcula_ponto_corte_1D(limiar, bias, peso_entrada_x1): 
    ponto_corte_em_x1 = (limiar - bias)/peso_entrada_x1
    return ponto_corte_em_x1

def calcula_ponto_corte_2D(limiar, bias, peso_entrada_x1, peso_entrada_x2): 
    ponto_corte_em_x1 = (limiar - bias)/peso_entrada_x1
    ponto_corte_em_x2 = (limiar - bias)/peso_entrada_x2
    return ponto_corte_em_x1, ponto_corte_em_x2

def calcula_ponto_corte_3D(limiar, bias, peso_entrada_x1, peso_entrada_x2, peso_entrada_x3): 
    ponto_corte_em_x1 = (limiar - bias)/peso_entrada_x1
    ponto_corte_em_x2 = (limiar - bias)/peso_entrada_x2
    ponto_corte_em_x3 = (limiar - bias)/peso_entrada_x3
    return ponto_corte_em_x1, ponto_corte_em_x2, ponto_corte_em_x3

