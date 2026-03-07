import re

texto = '''
ONLINE 192.168.0.1 GHIJK active
OFFLINE 192.168.0.2 GHIJK inactive
OFFLINE 192.168.0.3 GHIJK active
ONLINE 192.168.0.4 GHIJK active
ONLINE 192.168.0.5 GHIJK inactive
OFFLINE 192.168.0.6 GHIJK active
'''

# LOOKAROUND
# busca por padrões que satisfazem as expressões sobre a condição de ter um padrão espefico a frente (lookahead) ou a trás (lookbehind)
# pode ser positive (tem aquele padrão) ou negative (não tem aquele padrão)

# positive lookahead
print("positive lookahead")
print(re.findall(r"\w+\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+(?=active)", texto)) # captura o IP quando termina com active
print(re.findall(r"(?=.*inactive).+", texto)) # captura a linha quando termina com inactive
print()

# negative lookahead
print("negative lookahead")
print(re.findall(r"\w+\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+(?!active)", texto)) # captura o IP quando NÃO termina com active
print()

# # positive lookbehind
print("positive lookbehind")
print(re.findall(r"\w+(?<=ONLINE)\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+\w+", texto)) # captura o IP quando antes dele tem a palavra ONLINE
print()

# # negative lookbehind
print("negative lookbehind")
print(re.findall(r"\w+(?<!ONLINE)\s+(\d+\.\d+\.\d+\.\d+)\s+\w+\s+\w+", texto)) # captura o IP quando antes dele NÃO tem a palavra ONLINE
print()