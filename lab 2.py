import hashlib

iin = "040511600738"  # замени на свой ИИН
num = 0

while True:
    text = iin + str(num)
    hash_value = hashlib.sha256(text.encode()).hexdigest()
    if hash_value.startswith("00"):
        print(f"Найдено значение: {text}")
        print(f"Хэш: {hash_value}")
        break
    num += 1
