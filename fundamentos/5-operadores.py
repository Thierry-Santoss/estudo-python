num1 = int(input("Digite o primeiro número:\n"))
num2 = int(input("Digite o segundo número:\n"))

# Aritméticas

sum = num1 + num2
sub = num1 - num2
div = num1 / num2
mult = num1 * num2
mod = num1 % num2
exp = num1**num2

print(
    f"Soma = {num1} + {num2} = {sum}\n"
    f"Subtração = {num1} - {num2} = {sub}\n"
    f"Divisão = {num1} / {num2} = {div}\n"
    f"Multiplicação = {num1} * {num2} = {mult}\n"
    f"Modulo = {num1} % {num2} = {mod}\n"
    f"Exponiciação = {num1} ** {num2} = {exp}\n"
)

# Comparação
maior = num1 > num2
menor = num1 < num2
igual = num1 == num2
diferente = num1 != num2
maiorIgual = num1 >= num2
menorIgual = num1 <= num2

print(
    f"{num1} > {num2} = {maior}\n"
    f"{num1} < {num2} = {menor}\n"
    f"{num1} == {num2} = {igual}\n"
    f"{num1} != {num2} = {diferente}\n"
    f"{num1} >= {num2} = {maiorIgual}\n"
    f"{num1} <= {num2} = {menorIgual}\n"
)

# Atribuição
num1 += 1 # num1 = num1 + 1
num1 -= 1 # num1 = num1 - 1
num1 *= 1 # num1 = num1 * 1
num1 /= 1 # num1 = num1 / 1
