# Peça ao usuário uma palavra e exiba-a invertida, sem usar [::-1].
# Dica: utilize um for percorrendo de trás para frente ou reversed().
palavra = input("Digite alguma palavra: ")
invertida = "".join(reversed(palavra))
print(f"A sua palavra invertida é {invertida}")