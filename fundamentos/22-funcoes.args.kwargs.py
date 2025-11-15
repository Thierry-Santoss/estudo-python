"""
*args - Utilizamos ele quando não temos certeza de quantos argumentos queremos ter numa função. Os argumentos são passados como uma tupla.

"""


# 1 - Soma de números
def sum(*num):
    sum_total = 0
    for n in num:
        sum_total += n

    print(f"Soma é: {sum_total}")


sum(7)
sum(7, 9)
sum(7, 9, 10, 11)
sum(7, 9, 10, 11, 15, 18, 1, 0)

"""
  **kwargs - Além dos valores podemos passar também as respectivas chaves para cada argumento. Os argumentos é passado como um dicionário
"""


# 2 - Apresentação de Cursos
def presentation(**data):
    for key, value in data.items():
        print(f"{key} - {value}")


print("Lista de Cursos:")
presentation(name="Python", category="Backend", level="Iniciante")
presentation(name="Visão Computacional com Python", category="IA", level="Avançado")
presentation(name="Dashboard com Dash", category="Data Science", level="Intermediario")
