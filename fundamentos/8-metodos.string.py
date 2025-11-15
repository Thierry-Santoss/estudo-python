movieName = "Top Gun"
movieDescription = """Top Gun Maverick, é um filme de aviação e aventura,
muito consagrado na indústria"""

print(movieName.upper()) # Tudo maiúsculo
print(movieName.lower()) # Tudo minúscula
print(movieName.capitalize()) # Primeira Letra maiúscula
print(movieName.title()) # Primeira Letra maiúscula
print(movieName.center(10, '-')) # Retorna a string centralizada com caractere de preenchimento
print(movieName.find("u")) # Retorna a posição de um determinado caractere
print(movieName.count("o")) # Conta caracteres
print(movieName.replace("Top", "Matrix")) # Altera elemento por outro
print(movieDescription.split(',')) # Divide a string em partes 