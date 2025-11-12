# ---
# 📙 Python para Todos | Aula 3: Estruturas Condicionais e Repetição
# Autor: Misllen Silva
# Descrição: Aprendendo a tomar decisões e repetir ações no Python com if, for e while.
# ---

# 🧠 Introdução
# Muitas vezes queremos que o programa decida o que fazer dependendo de uma condição.
# Para isso, usamos o famoso if... else!

# ---
# ✅ Estruturas condicionais (if / elif / else)

idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Você é maior de idade ✅")
elif idade >= 12:
    print("Você é adolescente 😎")
else:
    print("Você é criança 👶")

# ---
# 💡 Podemos combinar condições com operadores lógicos:
# and → e
# or → ou
# not → negação

nota = float(input("Digite sua nota (0 a 10): "))

if nota >= 7:
    print("Aprovado 🎉")
elif nota >= 5:
    print("Recuperação ⚠️")
else:
    print("Reprovado ❌")

# ---
# 🔁 Estruturas de repetição
# Usamos loops para repetir instruções automaticamente.

# 🌀 for → usado quando sabemos quantas vezes repetir
for i in range(5):
    print("Repetição número:", i + 1)

# 🧮 Exemplo: tabuada de multiplicação
numero = int(input("Digite um número para ver a tabuada: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)

# ---
# ⏳ while → usado quando queremos repetir até uma condição parar de ser verdadeira

contador = 0
while contador < 5:
    print("Contador:", contador)
    contador += 1

print("Fim do loop!")

# ---
# 🚀 Exemplo prático: login com tentativa
senha_correta = "python123"
tentativa = input("Digite sua senha: ")

while tentativa != senha_correta:
    print("Senha incorreta! 😅 Tente novamente.")
    tentativa = input("Digite sua senha: ")

print("Acesso permitido! 🔓")

# ---
# 🎯 Desafios finais

# 1️⃣ Crie um programa que peça 3 notas e diga se o aluno foi aprovado, reprovado ou está em recuperação.
#    - Aprovado → média >= 7
#    - Recuperação → média entre 5 e 6.9
#    - Reprovado → média < 5

# 2️⃣ Crie um programa que pergunte um número e mostre a contagem regressiva até 0.

# 3️⃣ Faça um jogo de adivinhação:
#    - O programa escolhe um número secreto (use random)
#    - O usuário tenta adivinhar até acertar 🎯

# Dica:
# import random
# numero_secreto = random.randint(1, 10)
