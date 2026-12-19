# Exercício 2: Controle de Estoque de E-commerce (Logística): um e-commerce começou o dia com 250 unidades de um smartphone no estoque. Durante o dia, foram vendidos 78 unidades e chegaram mais 100 unidades de um fornecedor. Atualize a variável de estoque e exiba o saldo final.

estoque_inicial = 250
smartphone_vendidos = 78
reposicao_smartphone = 100
estoque_final = (estoque_inicial - smartphone_vendidos) + reposicao_smartphone

print('O estoque final de smartphones será de', estoque_final)
