# Programa: pdv.py
# Autor: Pedro
# e-mail: seuemail@email.com
# Versão: 4.0
# Objetivo: Script que simula um PDV de mercado 

produto = input("Nome do produto: ")
preco = float (input("Preço unitário (ex: 9.90): "))
qtd = int(input("quantidade: "))

if preco <= 0 or qtd <= 0:
    print("erro: preço ou quantidade devem ser maiores que zero.")
else:
    subtotal = qtd * preco

desconto = 0.0

if subtotal >= 100:
    #Aqui entra o encadeamento: dentro do bloco do ">=100"
    if subtotal >= 200:
        desconto = subtotal * 0.15
    else:
        desconto = subtotal * 0.10
else:
    desconto = 0.0
total = subtotal - desconto

print("\n=== RESUMO ===")
print("Produto: ", produto)
print("Preço: ", preco)
print("Qtd: ", qtd)

print(f"Subtotal: {subtotal:.2f}")

print("Desconto: R$", desconto)
print("Total: R$", total)








