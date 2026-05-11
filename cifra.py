texto = "Eu gosto de maça"

print(texto.split(" "))
print("-".join(texto.split(" ")))

print(texto.upper())
print(texto.lower())
print(texto.strip())
print(len(texto.strip().split(" ")))





nomes = input ("digite o seu nome:").strip()
print(nomes.upper())
print(nomes.lower())


if len(texto) < 6 :
    print ("A sua senha esta curta de mais coloca um pouquinho mais")

print(texto.lower())
print(texto.split())
print(texto.lower())
print(texto.lower())
print(texto.lower())





alfabeto = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

texto = input("Por favor, escreva uma mensagem: ").upper()
modo = input("Escolha uma opção (E para criptografar / D para descriptografar): ").upper()

resultado = ""

for caractere in texto:
    if caractere in alfabeto:
        posicao = alfabeto.find(caractere)

        if modo == 'E':
            nova_posicao = (posicao + 3) % len(alfabeto)

        elif modo == 'D':
            nova_posicao = (posicao - 3) % len(alfabeto)

        resultado += alfabeto[nova_posicao]

    else:
        resultado += caractere

print(f"Resultado: {resultado}")
