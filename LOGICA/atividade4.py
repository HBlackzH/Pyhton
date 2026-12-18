# Exercício 4: Análise de Margem de Lucro (Financeiro): uma consultoria faturou R$ 15.000,00 em um projeto. Os custos fixos foram de R$ 5.000,00 e o imposto sobre o faturamento é de 15%. Calcule o imposto, o lucro líquido e a margem de lucro (Lucro / Faturamento). No final, crie uma variável booleana chamada meta_atingida que verifica se a margem de lucro é superior a 0.30 (30%).

faturamento_projeto = 15000
custos_fixos = 5000
imposto = 0.15
valor_imposto = faturamento_projeto * imposto
lucro_liquido = (faturamento_projeto - custos_fixos) - valor_imposto
margem_lucro = lucro_liquido / faturamento_projeto
meta = margem_lucro > 0.3

print('Valor dos impostos:', valor_imposto)
print('Lucro liquido:', lucro_liquido)
print('Margem de lucro:', margem_lucro)
print('Meta atingida?', meta)
