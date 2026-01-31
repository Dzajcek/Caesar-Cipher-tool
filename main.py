def encrypt(plain_text, shift):
    cipher_text = ""
    for char in plain_text:
        if char.isalpha():
            start = ord("a") if char.islower() else ord("A")
            new_char = chr((ord(char) - start + shift) % 26 + start)
            cipher_text += new_char
        else:
            cipher_text += char
    return cipher_text

def brute_force_attack(cipher_text):
    print("\nStarting brute-force attack...")
    print("-" * 30)
    for shift in range(26):
        print(f"Key {shift:2}: {encrypt(cipher_text, -shift)}")
    print("-" * 30)

def main():
    print("--- Caesar Cipher Tool ---")
    user_input = input("Enter text: ")
    key = int(input("Enter shift (1-25): "))

    encrypted = encrypt(user_input, key)
    print(f"\nEncrypted message: {encrypted}")

    choice = input("\nDo you want to brute-force this message? (y/n): ")
    if choice.lower() == 'y':
        brute_force_attack(encrypted)

if __name__ == "__main__":
    main()