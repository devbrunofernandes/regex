import re

texto = '''
<p>Frase 1</p> <p>Frase 2</p> <p>Frase 3</p> <p>Frase 4</p> <div>Frase 5</div> 
'''

# grupos e retrovisores

# ( ) -> o que tiver escrito entre os parenteses corresponde a um grupo
# um grupo pode ser acessado novamente usando \k onde k é o numero do grupo (ex: tenho 1 grupo (abc) na expressao posso acessa-lo com \1)
# essa 'variavel' \1 salva ao criar um grupo é chamado em expressoes regulares de um retrovisor

print(re.findall(r"(<([pdiv]{1,3})>.*?<\/\2>)", texto))
# quando uma expressao regular se utiliza de grupos, o resultado passa a ser os resultados dos grupos especificados.

print(re.findall(r"<[pdiv]{1,3}>(.*?)<\/[pdiv]{1,3}>", texto)) # nesse exemplo uso o grupo para retornar somente a parte de dentro das tags

# ao utilizar a sequencia ?: no inicio de um grupo, especificamos que o grupo não deve ser salvo na memoria, ou seja não gera um retrovisor e também não é retornado pela expressão
print(re.findall(r"<([pdiv]{1,3})>(?:.*?)<\/[pdiv]{1,3}>", texto))

cpf = "147.852.963-12"
print(re.findall( r"((?:[0-9]{3}\.){2}[0-9]{3}-[0-9]{2})", cpf)) # esse exemplo cria um grupo somente para aplicar um quantificador, então ele é marcado com ?: para não ser salvo


print(re.sub(r"(<(.+?)>)(.*?)(/\2)", r"\1'\3'\4", texto))