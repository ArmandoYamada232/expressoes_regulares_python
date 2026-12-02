import re


texto = """ 
<p> FRASE0 </p>
<p> FRASE1 </p>
<p> FRASE2 </p>
<p> FRASE3 </p>
<div> FRASE4 </div>
"""

print(re.sub(r'<.+>',r'"',texto,flags=re.I ))