# Na programação existe uma coisa que tem varios Nomes, Tipo:
# Conversão de tipos, Coerção, Type convertion, Typecasting ou corcion(todas são a mesma coisa com nome diferentes).

# Concatenar significa junta duas coisa.
# Tipos imutáveis e primitivos:
# str, int, float, bool

print('a' + 'b')

print(1 + 2)

print('1' + 1)
#Nessa caso ocorrerá um erro porque o python não aceitar somar uma str(string/texto) com um int(número) e irá gerar um TypeErro

#Conversão de tipo:
print('1', type('1'))
print(int('1'), type(int('1')))
print(int('1') + 1)
print(float('1') + 1)
print(str(1) + '1')
print(bool('1') == 1)
