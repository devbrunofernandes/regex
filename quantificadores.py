import re

texto = '''
Era uma vez, numa pequena vila à beira-mar, um pescador chamado Pedro que saía todos os dias antes do amanhecer. 

Certa manhã, a rede veio mais pesada que o habitual, não com peixes, mas com um antigo baú de madeira. Ao abri-lo, seus olhos brilharam com o conteúdo surpreendente, mudando sua vida para sempre.
Peeeeeeedroooooo
'''


# meta caracteres quantificadores: * + ? { }
# sao aplicados ao elemento a esquerda do quantificador

# + -> busca pelo elemento 1 ou mais vezes
print(re.findall(r"Pe+dro+", texto))

# * -> busca pelo elemento 0 ou mais vezes
print(re.findall(r"t*habitual", texto))

# ? -> elemento pode ou nao existir
print(re.findall(r"maa?deira", texto))

# { } -> busca por ocorrencia do elemento no intervalo especificado (ex: {1, 2} de uma ate duas vezes)
print(re.findall(r"Pe{,7}dro", texto))
print(re.findall(r"Pe{7}dro", texto))
print(re.findall(r"Pe{2,4}dro", texto))