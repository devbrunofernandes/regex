import re
# quantificadores greedy e non-greedy (lazy)

texto = '''
<p>Frase 1</p> <p>Frase 2</p> <p>Frase 3</p> <p>Frase 4</p> <div>Frase 5</div> 
'''

# nessa expressao ele vai tentar ler o maximo de informacao - greedy
# entao ele vai achar a primeira tag <p> que satisfaz o inicio da expressao, a partir dai vai ler o maximo possivel ate a ultima tag </div> que satisfaz o final da expressao.
print(re.findall(r"<[pdiv]{1,3}>.*<\/[pdiv]{1,3}>", texto))

# nessa outra com a interrogacao, ele para quando encontra um match valido no texto - lazy
# entao quando ele encontra a primeira sequencia de fechamento </p> ele identifica como um match e segue a partir dai, continuando o processo para cada uma das tags.
print(re.findall(r"<[pdiv]{1,3}>.*?<\/[pdiv]{1,3}>", texto))