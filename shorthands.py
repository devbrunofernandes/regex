import re

texto = '''
Era uma vez, numa pequena vila à beira-mar, um pescador chamado Pedro que saía todos os dias antes do amanhecer. 

Certa manhã, a rede veio mais pesada que o habitual, não com peixes, mas com um antigo baú de madeira. Ao abri-lo, seus olhos brilharam com o conteúdo surpreendente, mudando sua vida para sempre.
Peeeeeeedroooooo
'''

# shorthands ou atalhos
# para qualquer atalho, a versao maiuscula significa a negação do efeito dele.

# \w inclui todos os caracteres padrão dos idiomas
print(re.findall(r"\w+", texto))

print(re.findall(r"\W+", texto))

# \d inclui digitos
print(re.findall(r"\d+", texto))

# \s inclui espaços em branco e quebra de linhas.
print(re.findall(r"\s+", texto))

# \b busca por uma borda especificada, no começo ou no final das palavras
print(re.findall(r"\bpe\w+", texto, flags=re.I)) # busca pelas palavras que começam com "pe"