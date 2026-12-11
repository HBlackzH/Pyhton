# Precedência dos operadores(ordem que o python vai fazer os calculos)
# 1. (n + n) - Tudo que tiver em parênteses será feito primeiro
# 2. ** - exponenciação logo depois
# 3. * / // % - estao no mesmo nivel(se forem executadas juntas, o sistema ira ler da esquerda para a direita)
# 4. + - - mais e menos são sempre os ultimos

conta_1 = 1 + 1 ** 5 + 5 # 7
# Em python ele ler os codigos por linhas de cima para baixa, então podemos mudar o valor de uma varivel a qualquer comento
conta_1 = 1024
conta_2 = (1 + 1) ** (5 + 5) # 1024
conta_3 = (1 + int(0.5 + 0.5)) ** (5 + 5) # 1024

print(conta_1)
print(conta_2)
print(conta_3)

