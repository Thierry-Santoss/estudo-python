# 1 - Fatorial de um número
def factorial(num):
    if num == 1:
        return 1

    return num * factorial(num - 1)


# number = int(input("Digite o número para o fatorial:\n"))
# print(f"O Fatorial de {number} é {factorial(number)}")


# 2 - Soma total de um número
def total_sum(num):
    if num == 1:
        return 1

    return num + total_sum(num - 1)


number = int(input("Digite o número para somar:\n"))
listNumbers = [i + 1 for i in range(number)]
print(f"A soma total de {listNumbers} é {total_sum(number)}")
