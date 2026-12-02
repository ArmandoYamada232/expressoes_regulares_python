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
jão
'''

texto2 = "João ama ser amado"

print(re.findall(r'jo+ão+',texto,flags=re.IGNORECASE))

# 1 ou n
print(re.sub(r'jo+ão+',r'Casassi', texto,flags=re.IGNORECASE))

# 0 ou n
print(re.sub(r'jo*ão*', r'prostata', texto, flags=re.IGNORECASE))

# {min,max}
# {10,} 10 ou mais
# {,10} até 10
# {10} especificamente 10
# {5,10} acrescentar um range
print(re.sub(r'jo{1,10}ão{1,10}', r'tejo', texto, flags=re.IGNORECASE))

print(re.findall(r've{3}m{1,10}', texto, flags=re.IGNORECASE))

print(re.findall(r'ama[do]{2}', texto2, flags=re.IGNORECASE))
print(re.findall(r'ama[do]*', texto2, flags=re.IGNORECASE))