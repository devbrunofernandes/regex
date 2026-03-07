import re

texto = '''
Era uma vez, numa pequena vila à beira-mar, um pescador chamado Pedro que saía todos os dias antes do amanhecer. 

Certa manhã, a rede veio mais pesada que o habitual, não com peixes, mas com um antigo baú de madeira. Ao abri-lo, seus olhos brilharam com o conteúdo surpreendente, mudando sua vida para sempre.
Peeeeeeedroooooo
'''

# meta caracteres: . ^ $ * + ? { } [ ] \ | ( )

#  | -> significa o operador 'ou'
print(re.findall(r"Pedro|peixes", texto))

# . -> significa qualquer caracter (com exceção da quebra de linha), funciona com um curinga.
print(re.findall(r"p....", texto))

# [ ] -> significa um conjunto de caracteres
print(re.findall(r"[Pp]e", texto))

print(re.findall(r"[A-z]e", texto)) # possivel de utilizar com - para indicar um range de caracteres

cpf = "cpf: 147.852.963-12"

# ^ -> significa começa com
print(re.findall( r"^((?:[0-9]{3}\.){2}[0-9]{3}-[0-9]{2})", cpf))

# [^] -> no inicio de um conjunto, esse caracter funciona como uma negação (ex: quero algo que não está entre a e f [^a-f])
print(re.findall( r"[^a-z]+", cpf)) # captura todos os caracteres que não estão entre a-z

# $ -> significa termina com
print(re.findall( r"((?:[0-9]{3}\.){2}[0-9]{3}-[0-9]{2})$", cpf))