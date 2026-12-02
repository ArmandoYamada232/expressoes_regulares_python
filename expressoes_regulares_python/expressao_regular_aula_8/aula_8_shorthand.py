import re

texto = '''
João trouxe    flores para sua amada namorada em 10 de janeiro de 1970,
Maria era o nome dela.
Foi um ano excelente na vida de joão. Teve 5 filhos, todos adultos atualmente.
maria, hoje sua esposa, ainda faz aquele café com pão de queijo nas tardes de
domingo. Também né! Sendo a boa mineira que é, nunca esquece seu famoso
pão de queijo.
Não canso de ouvir a Maria:
"Joooooooooãooooooo, o café tá prontinho aqui. Veeemm"!
'''

print(re.findall(r'[a-z0-9]+', texto, flags=re.I))

# sem o shorthands
print(re.findall(r'[a-z0-9À-ú]+', texto, flags=re.I))

# com shorthands que pega letras, maiúsculas, minúsculas, acentuadas e números
print(re.findall(r'\w+', texto, flags=re.I))

# negação usando o shorthands (W maiúsculo)
print(re.findall(r'\W+', texto, flags=re.I))

# encontrar digitos de 0-9
print(re.findall(r'\d+', texto,flags=re.I))

# não encontrar digitos de 0-9
print(re.findall(r'\D+', texto,flags=re.I))

# encontra qualquer espaço em branco
print(re.findall(r'\s+', texto,flags=re.I))

# encontra qualquer coisa sem ser espaço em branco
print(re.findall(r'\S+', texto,flags=re.I))

# com a flag que pega todos os ASCII
print(re.findall(r'[a-zA-Z0-9]+', texto,flags=re.A))

# encontra string vazia no começo ou fim de palavras
print(re.findall(r'\bflo\w+', texto, flags=re.I))

# não encontra string vazia no começo ou fim de palavras
print(re.findall(r'\Bflo\w+', texto, flags=re.I))
