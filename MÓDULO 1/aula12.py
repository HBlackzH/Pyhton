# Método format

a = 'A'
b = 'B'
c = 1.1

# format(a, b, c) as variaves dentro se chamam argumentos.
# format(a, b, nome3=c) ja a variavel c agora se chama parametro nomeado, toda vez que demos um nome para uma varivel, todas as proximas variaveis depois dela também tem que ter nome.
# As {} puxaram os valores dentro do .format na ordem que estão.
# na programação, tudo que tem um indice/ordem a ser seguida, começa do número 0.

# string = 'a={} b={} c={:.2f} c={}' dessa maneira ocorrera um erro porque estamos buscando uma valor que não existe.
string = 'a={nome1} b={nome2} c={nome3:.2f} d={nome1}' # Dessa forma não estamos buscando mais um valor novo, na verdade estamos repetindo um ja existente.
# agora que demos um nome para a varivel c, toda vez que quisemos chamar ela, temos que chamar pelo nome e não pelo número da fila que ela está.

formato = string.format(nome1=a, nome2=b, nome3=c)
# toda função que estiver dentro de uma string, se chama método, nesse caso o .format é um método.

print(formato)
