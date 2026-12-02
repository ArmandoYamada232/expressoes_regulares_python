# Biblioteca Re
""" Utilização do search para vê se o que eu procuro está na string

para escrever uma expressão regular
re(da biblioteca) re.expressao(r'')

encontre na minha string a expressão regular """

import re

string = "Esta é uma string para expressões regulares"

# search - Encontra a palavra na string e quando ela começa e termina e retorna um objeto match
print(re.search(r'uma',string))

# findall - Busca todas às vezes que determinada palavra aparece na string e mostra como lista
print(re.findall(r'uma', string))

# sub - Essa função serve para substituir
# esse segundo r é o que eu quero substituir
print(re.sub(r'uma', r'ABCD',string))

# parametro de mudar só a primeira palavra que encontrar
print(re.sub(r'uma', r'ABCD',string, count=1))

"""
compile - forma interessante de reutilizar as expressões regulares caso precise

variável = re.compile(r'nome do que eu quero achar')
print(variavel.funçãoRegular(variável que contem a string))
"""

