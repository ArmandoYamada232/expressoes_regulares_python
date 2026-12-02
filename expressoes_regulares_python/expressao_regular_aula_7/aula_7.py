import re

# meta caracteres: ^ $

cpf = "133.080.780-25"

print(re.findall(r'^((?:[0-9]{3}\.){2}[0-9]{3}-[0-9]{2})$',cpf, flags=re.I))