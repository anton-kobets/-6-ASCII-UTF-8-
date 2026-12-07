def to_lower_code(char):
    code = ord(char)
    if 65 <= code <= 90:
        return code + 32
    return code


text = input("Введіть рядок: ")

left = 0
right = len(text) - 1
is_palindrome = True

while left < right:
    if to_lower_code(text[left]) != to_lower_code(text[right]):
        is_palindrome = False
        break
    left += 1
    right -= 1

if is_palindrome:
    print(f'Рядок "{text}" є паліндромом')
else:
    print(f'Рядок "{text}" не є паліндромом')