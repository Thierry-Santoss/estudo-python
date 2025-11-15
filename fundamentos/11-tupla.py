filmsTupla = (
    "Inception",
    "The Shawshank Redemption",
    "The Dark Kgnith",
    "Pulp Fiction",
    "Interstellar",
)

print(type(filmsTupla))

# 1 - Buscar os dois primeiros itens da tupla
print(filmsTupla[:2])

# 2 - Buscar o último item da tupla
print(filmsTupla[-1])

# 3 - Buscar filmes até uma determinada posição
print(filmsTupla[:3])

# 4 - Buscar filmes de uma posição em diante
print(filmsTupla[2:])

# 5 - Recuperar um item da tupla pelo nome
print(filmsTupla.index("Pulp Fiction"))
