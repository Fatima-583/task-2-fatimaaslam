"""
main.py
-------
DecodeLabs | Cyber Security Project 2 - Basic Encryption & Decryption
Interactive command-line tool.

Deliverables checklist (from the slides):
  [x] Implement the IPO Cycle              -> caesar_cipher.py
  [x] Apply the Math: ord(), chr(), % 26    -> caesar_cipher.py
  [x] Handle Edge Cases (Spaces/Punctuation)-> caesar_cipher.py
  [x] Validate with Decryption Function     -> this menu (auto-verifies)
  [+] Bonus: user-chosen shift key          -> this menu
  [+] Bonus: Vigenere cipher                -> vigenere_cipher.py
  [+] Bonus: brute-force demo of the "Tiny Key Space" vulnerability
"""

import caesar_cipher
import vigenere_cipher


def divider():
    print("-" * 50)


def run_caesar():
    divider()
    print("CAESAR CIPHER  (mono-alphabetic shift)")
    divider()
    text = input("Enter text to encrypt: ")

    while True:
        try:
            key = int(input("Enter shift key (e.g. 3): "))
            break
        except ValueError:
            print("Please enter a whole number.")

    encrypted = caesar_cipher.encrypt(text, key)
    decrypted = caesar_cipher.decrypt(encrypted, key)

    print("\n--- OUTPUT ---")
    print(f"Plaintext : {text}")
    print(f"Key (n)   : {key}")
    print(f"Encrypted : {encrypted}")
    print(f"Decrypted : {decrypted}")
    print(f"Validation: {'PASSED (matches original)' if decrypted == text else 'FAILED'}")

    if input("\nRun brute-force demo on this ciphertext? (y/n): ").lower() == "y":
        caesar_cipher.brute_force(encrypted)


def run_vigenere():
    divider()
    print("VIGENERE CIPHER  (bonus: keyword-based polyalphabetic shift)")
    divider()
    text = input("Enter text to encrypt: ")
    key = input("Enter a keyword (letters only, e.g. LEMON): ")

    try:
        encrypted = vigenere_cipher.encrypt(text, key)
        decrypted = vigenere_cipher.decrypt(encrypted, key)
    except ValueError as e:
        print(f"Error: {e}")
        return

    print("\n--- OUTPUT ---")
    print(f"Plaintext : {text}")
    print(f"Key       : {key}")
    print(f"Encrypted : {encrypted}")
    print(f"Decrypted : {decrypted}")
    print(f"Validation: {'PASSED (matches original)' if decrypted == text else 'FAILED'}")


def main_menu():
    while True:
        divider()
        print("DecodeLabs | Cyber Security - Project 2")
        print("Basic Encryption & Decryption")
        divider()
        print("1. Caesar Cipher (core requirement)")
        print("2. Vigenere Cipher (bonus)")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            run_caesar()
        elif choice == "2":
            run_vigenere()
        elif choice == "3":
            print("Goodbye! Data Confidentiality: mission complete.")
            break
        else:
            print("Invalid option, please choose 1, 2, or 3.")


if __name__ == "__main__":
    main_menu()
