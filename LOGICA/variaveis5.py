# Exercício 5: Conversão de Tempo de Contrato (Gestão de Projetos): um contrato de manutenção de software tem a duração de 40 meses. O cliente quer ver esse tempo no formato: "X anos e Y meses". Utilize os operadores de divisão inteira e resto da divisão para converter os 40 meses.

contrato = 40
meses = 12
total_anos = contrato // meses
resto_meses = contrato % meses

print('O tempo total de contrato será de', total_anos, 'anos e', resto_meses, 'meses')
