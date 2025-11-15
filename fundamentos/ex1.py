# EX1:
# primeiroNome = input("Digite o nome:\n")
# segundoNome = input("Digite o nome:\n")

# nomeFormatado = f"{segundoNome} {primeiroNome}"
# print(nomeFormatado)

# EX2:
# texto = "Python é muito interessante"
# palavras = texto.split()
# textoInvertido = " ".join(palavras[::-1])
# print(textoInvertido)

# EX3:
texto1 = "Arara"
texto2 = "python"

texto1_format = texto1.lower().replace(" ", "")
texto2_format = texto2.lower().replace(" ", "")

palindromo1 = texto1_format == texto1_format[::-1]
palindromo2 = texto2_format == texto2_format[::-1]

print(palindromo1)
print(palindromo2)