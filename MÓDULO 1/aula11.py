# Introdução f-strings

nome = 'Caio Henrique'
altura = 1.72
peso = 60
imc = 60 / altura ** 2

# Com esse f, podemos usar variaveis dentro das strigs usando o {}.
# Podemos usar esse comando :.2f para mostrar quantos numeros queremos após o ponto flutuante.
linha_1 = f'{nome} tem {altura:.2f} de altura,'
linha_2 = f'pesa {peso} quilos e seu imc é'
linha_3 = f'{imc:.2f}'

print(linha_1)
print(linha_2)
print(linha_3)