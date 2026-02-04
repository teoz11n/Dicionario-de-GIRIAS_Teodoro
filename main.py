# Dicionário inicial de memes
meme_dict = {
    "CRINGE": "Algo vergonhoso ou constrangedor",
    "STALKEAR": "Investigar a vida de alguém online",
}

meme_dict["VDD"] = "Abreviação da palavra verdade"
meme_dict["BISCOITAR"] = "Postar algo apenas para chamar a atenção"
meme_dict["HATER"] = "Pessoa que está constantemente criticando os outros"
meme_dict["VLW"] = "Abreviação da palavra valeu"

print("Bem-vindo ao dicionário de gírias modernas.")
print("Digite uma palavra em LETRAS MAIÚSCULAS para saber o significado.")
print("Pesquise até 5 palavras.")

for i in range(5):
    word = input("Digite uma palavra: ")

    if word in meme_dict:
        print("Significado:", meme_dict[word])
    else:
        print("Palavra não encontrada no dicionário.")

    print()
