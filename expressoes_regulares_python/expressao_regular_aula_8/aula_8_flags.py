import re

texto = """
131.768.460-53
055.123.060-50
955.123.060-90
"""
texto2 = """O João gosta de folia \n E adora ser amado"""

# Quando quiser mandar mais de uma flag é separar elas com o pipe |

print(re.findall(r'[a-z].+', texto2, flags=re.I))
print(re.findall(r'^o.*o$', texto2, flags=re.I | re.S))

# print(re.findall(r'[0-9].+', texto,))
# print(re.findall(r'\d{3}.+', texto))
# print(re.findall(r'^\d{3}\.\d{3}\.\d{3}-\d{2}$',texto, flags=re.M,))
