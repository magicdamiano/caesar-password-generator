import random
import string

def caesar_cipher(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def generate_password(base_word, length=12):
    shift = random.randint(1, 25)
    encrypted = caesar_cipher(base_word, shift)

    extras = string.digits + string.punctuation
    while len(encrypted) < length:
        encrypted += random.choice(extras)

    password_list = list(encrypted)
    random.shuffle(password_list)
    password = ''.join(password_list)

    return password, shift

def main():
    print("🔐 Caesar Cipher Password Generator 🔐")
    base_word = input("Enter a base word: ")
    length = input("Enter password length (default 12): ")

    try:
        length = int(length)
    except ValueError:
        length = 12

    password, shift = generate_password(base_word, length)
    print("\n✅ Generated Password:", password)
    print("(Caesar shift used:", shift, ")")

if __name__ == "__main__":
    main()
