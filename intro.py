# modulo das expressoes regulares
import re

string = "Este é um teste de expressões regulares."

# findall -> encontra todas as ocorrencias dentro do texto
print(re.findall(r"teste", string)) # retorna uma lista de todas as ocorrencias da expressao

# search -> encontra a primeira ocorrencia
print(re.search(r"teste", string)) # retorna um objeto 'Match' que diz onde comeca e termina a expressao

# sub -> substituir caracteres dentro do texto
print(re.sub(r"teste", "ABCD", string, count=1)) # substitui nos 'count' locais que encontrar a expressao

# compile -> compila uma expressao regular para ser reutilizada
regexp = re.compile(r"teste")
print(regexp.search(string)) # chama as funcoes como metodo do objeto da expressao compilado