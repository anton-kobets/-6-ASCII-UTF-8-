text = input("Введіть рядок: ")

uppercase = 0
lowercase = 0
digits = 0
spaces = 0
others = 0

for char in text:
    code = ord(char)
    if 65 <= code <= 90:
        uppercase += 1
    elif 97 <= code <= 122:
        lowercase += 1
    elif 48 <= code <= 57:
        digits += 1
    elif code == 32:
        spaces += 1
    else:
        others += 1

print(f"Великі латинські літери: {uppercase}")
print(f"Малі латинські літери: {lowercase}")
print(f"Цифри: {digits}")
print(f"Пробіли: {spaces}")
print(f"Інші символи: {others}")
print(f"Усього символів: {uppercase + lowercase + digits + spaces + others}")