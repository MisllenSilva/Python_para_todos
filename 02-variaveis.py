# ---
# 📗 Python para Todos | Aula 2: Variáveis e Tipos de Dados
# Autor: Misllen Silva
# Descrição: Entendendo os tipos de dados no Python e como usá-los em programas reais.
# ---

# 🔤 Tipos básicos de dados:
# int → números inteiros (ex: 1, 2, 3)
# float → números decimais (ex: 3.14, 9.8)
# str → textos (ex: "Python é legal")
# bool → verdadeiro ou falso (True / False)

idade = 25
altura = 1.68
nome = "Misllen"
estudante = True

print("Tipo de idade:", type(idade))
print("Tipo de altura:", type(altura))
print("Tipo de nome:", type(nome))
print("Tipo de estudante:", type(estudante))

# ---
# 🔄 Conversão de tipos (casting)
# Podemos converter um tipo para outro, quando faz sentido.

numero = "10"
print("Antes:", type(numero))

numero = int(numero)  # converte texto em número inteiro
print("Depois:", type(numero))

# ---
# 🧮 Exemplo prático: Calculadora simples
# O usuário informa dois números, e o programa mostra o resultado das operações.

print("🔹 Calculadora Simples 🔹")

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

print("Soma:", n1 + n2)
print("Subtração:", n1 - n2)
print("Multiplicação:", n1 * n2)
print("Divisão:", n1 / n2)

# ---
# 📆 Exercício bônus:
# Peça o ano de nascimento do usuário e calcule sua idade atual.

ano_nascimento = int(input("Digite o ano em que você nasceu: "))
ano_atual = 2025

idade = ano_atual - ano_nascimento
print("Você tem aproximadamente", idade, "anos 🎉")

# ---
# 🧩 Desafio:
# 1️⃣ Crie uma variável chamada "cidade"
# 2️⃣ Peça para o usuário digitar o nome da cidade onde mora
# 3️⃣ Mostre uma frase: "Você mora em [cidade]. Que lugar incrível!"

cidade = input("Digite o nome da sua cidade: ")
print("Você mora em", cidade + ". Que lugar incrível! 🌆")
