# Exercício 3: Divisão de Cargas (Logística/Transporte): uma transportadora precisa levar 1.250 caixas em caminhões pequenos. Cada caminhão suporta exatamente 12 caixas. Quantos caminhões sairão totalmente cheios? (Use //) e quantas caixas sobrarão para serem enviadas em uma última viagem menor? (Use %).

caixas = 1250
capacidade_caminhoes = 12
caminhoes_completos = caixas // capacidade_caminhoes
resto_carga = caixas % capacidade_caminhoes

print('Número de caminhões cheios é de', caminhoes_completos)
print('O total de caixas sobrando será de', resto_carga)
