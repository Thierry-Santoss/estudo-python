# Função de potência de um número
power = lambda num: num**2

print(power(2))
print(power(5))

# Função que verifica se o número é par
is_even = lambda x: x % 2 == 0

print(is_even(2))
print(is_even(3))

# Função que divide um número por outro
div_num = lambda x, y: x / y

print(div_num(10, 2))
print(div_num(6, 2))

# Função que inverte uma string
reverse_string = lambda s: s[::-1]

print(reverse_string("thierry"))
print(reverse_string("kauan"))

# Funcionalidades relacionadas aos filmes
moviesList = ["Titanic", "The Godfather", "Inception", "Jurassic Park"]
ratings = {
    "Titanic": [8.5, 9.0, 7.5],
    "The Godfather": [9.5, 5.0, 1.5],
    "Inception": [3.5, 8.0, 2.5],
    "Jurassic Park": [7.5, 7.0, 0.5],
}

# Função para calcular a média de avaliações de um filme
average_rating = lambda movie_name: sum(ratings[movie_name]) / len(ratings[movie_name])
print(f"Média de Avaliação do filme Titanic: {average_rating("Titanic"):.2f}")

# Função que verifica se um filme está na lista
check_movie = lambda movie_name: movie_name in moviesList
print(
    f"Inception está na lista? {str(check_movie("Inception")).replace("True", "Sim").replace("False", "Não")}"
)

# Função para recomenar um filme com base na avaliação média
recommend_movie = (
    lambda movie_name: f"Recomendo assistir {movie_name} com média de {average_rating(movie_name):.2f}"
)

print(recommend_movie("Titanic"))
