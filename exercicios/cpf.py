import re

cpf = "025.258.963-10"

cpf_regex = re.compile(r"^\d{3}\.\d{3}\.\d{3}-\d{2}$")
print(cpf_regex.findall(cpf))

# usa negative lookahead para evitar de capturar sequencias onde todos os digitos são iguais
cpf_regex = re.compile(
    r"^(?!(\d)\1{2}\.\1{3}\.\1{3}-\1{2})(\d{3}\.\d{3}\.\d{3}-\d{2})$",
    flags=re.MULTILINE
)

print(cpf_regex.findall(cpf))