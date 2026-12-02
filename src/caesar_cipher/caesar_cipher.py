ALPHABETS = {"Русский": "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"}


def caesar_cipher(s: str, k: int):
    for word in s.split():
        print(word, )


s = caesar_cipher("Hello kirill!", 3) 
print(s)