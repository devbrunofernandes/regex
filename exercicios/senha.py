import re

senhas = '''
4aQ3Og950>!}
0>pZE1c1[ev<
invalida
teste123
ABCDEFGHIJK
ABCDEFGHIJK123
'''

# sao validas somente com 10 ou mais caracteres. contendo minusculas e maiusculas e numeros
valida_senha = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9]).{10,}$", flags=re.M)
print(valida_senha.findall(senhas))

# sao validas somente com 10 ou mais caracteres. contendo maiscula
valida_senha = re.compile(r"^(?=.*[A-Z]).{10,}$", flags=re.M)
print(valida_senha.findall(senhas))

# sao validas somente com 10 ou mais caracteres. contendo maiscula e numeros
valida_senha = re.compile(r"^(?=.*[A-Z])(?=.*[0-9]).{10,}$", flags=re.M)
print(valida_senha.findall(senhas))
