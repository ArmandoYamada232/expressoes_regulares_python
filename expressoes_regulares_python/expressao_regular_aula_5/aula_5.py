import re


texto = """ 
<p> FRASE0 </p>
<p> FRASE1 </p>
<p> FRASE2 </p>
<p> FRASE3 </p>
<div> FRASE4 </div>"""

print(re.findall(r'FRASE.', texto, flags=re.I))
print(re.findall(r'<[pdiv]+>.*', texto, flags=re.I))