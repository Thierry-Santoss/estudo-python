name = input("Digite o nome do Filme:\n")
yearLaunch = int(input("Digite o ano de lançamento:\n"))
noteMovie = float(input("Digite a nota do filme:\n"))

# Alternativa 1
print("Dados do Filme")
print("=========================\n")
print("Alternativa 1")
print("Nome do Filme:", name)
print("Ano de lançamento:", yearLaunch)
print("Nota do Filme:", noteMovie)

# Alternativa 2
print("\nAlternativa 2")
print(
    "Nome do Filme:",
    name,
    "\nAno de lançamento:",
    yearLaunch,
    "\nNota do Filme:",
    noteMovie,
)

# Alternativa 3
print("\nAlternativa 3")
print(
    f"Nome do Filme: {name}\n"
    f"Ano de Lançamento: {yearLaunch}\n"
    f"Nota do filme: {noteMovie}"
)
