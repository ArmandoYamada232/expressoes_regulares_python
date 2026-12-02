import re
from pprint import pprint

ip = """
ONLINE 192.168.0.1 GHIJK active
OFFLINE 192.168.0.2 GHIJK inactive
OFFLINE 192.168.0.3 GHIJK active
ONLINE 192.168.0.4 GHIJK active
ONLINE 192.168.0.5 GHIJK inactive
OFFLINE 192.168.0.6 GHIJK active
a
"""


print(re.findall(r'\w+\s+(\d{1,3}.+\d{1,3}.+\d{1,3}.+\d{1,3}).+', ip, flags=re.I))

# positive lookahead - verifica se o que eu tô buscando existe na expressão e mostra
pprint(re.findall(r'\w+\s+(\d{1,3}.+\d{1,3}.+\d{1,3}.+\d{1,3})\s+\w+\s+(?=active)', ip, flags=re.I))

# negative lookahead - verifica se o que eu tô buscando não existe na expressão e mostra
pprint(re.findall(r'\w+\s+(\d{1,3}.+\d{1,3}.+\d{1,3}.+\d{1,3})\s+\w+\s+(?!active)', ip, flags=re.I))