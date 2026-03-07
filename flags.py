import re

texto = '''
Era uma vez, numa pequena vila à beira-mar, um pescador chamado Pedro que saía todos os dias antes do amanhecer. 

Certa manhã, a rede veio mais pesada que o habitual, não com peixes, mas com um antigo baú de madeira. Ao abri-lo, seus olhos brilharam com o conteúdo surpreendente, mudando sua vida para sempre.
Peeeeeeedroooooo
'''

# flags
print(re.findall(r"\w+", texto, flags=re.UNICODE)) # especifica a busca de caracteres UNICODE - re.U

print(re.findall(r"\w+", texto, flags=re.ASCII)) # especifica a busca de caracteres ASCII - re.A

print(re.findall(r"\w+", texto, flags=re.IGNORECASE)) # ignora a diferença de minusculas e maiusculas - re.I

cpfs = '''
131.768.460-53 ABC
055.123.060-50 DEF
955.123.060-90
'''

print(re.findall(r"^\d{3}\.\d{3}\.\d{3}\-\d{2}$", cpfs, flags=re.MULTILINE)) # altera o comportamento dos meta caracteres ^ e $ para a linha ao inves da string - re.M

print(re.findall(r".*\n$", texto, flags=re.MULTILINE | re.IGNORECASE)) # é possivel utilizar multiplas flags com o caracter pipe |