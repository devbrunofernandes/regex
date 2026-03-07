import re

telefones = '''
(21) 9 8852-5214
(11) 9955-1231
(35) 9 9975-4521
9 8571-5213
1234-5647
'''

tel_regex = re.compile(r"\(\d{2}\) \d? ?\d{4}-\d{4}", flags=re.M) # com DDD obrigatorio

print(tel_regex.findall(telefones))

tel_regex = re.compile(r"^(?:\(\d{2}\))? ?\d? ?\d{4}-\d{4}$", flags=re.M) # sem DDD obrigatorio

print(tel_regex.findall(telefones))