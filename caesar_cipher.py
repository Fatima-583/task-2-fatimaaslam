"""
caesar_cipher.py
-----------------
DecodeLabs | Cyber Security Project 2 - Basic Encryption & Decryption

Implements the Caesar Cipher following the IPO (Input -> Process -> Output) model:

    INPUT      : Plaintext (raw characters)
    PROCESS    : Algorithm (shift) + Key (n)
    OUTPUT     : Ciphertext (secured)

Encryption formula : E(x) = (x + n) % 26
Decryption formula  : D(x) = (x - n) % 26

Where x is the character's position in the alphabet (A=0 ... Z=25),
and n is the shift key. Since the same key both locks and unlocks the
message, this is a SYMMETRIC cipher.

Edge cases handled:
- Uppercase and lowercase letters are shifted independently (case preserved)
- Spaces, digits, and punctuation are passed through unchanged (not encrypted)
- Negative or oversized shift keys are normalized with % 26
"""

UPPER_BASE = ord('A')  # 65
LOWER_BASE = ord('a')  # 97
ALPHABET_SIZE = 26


def encrypt(plaintext: str, key: int) -> str:
    """
    Encrypts plaintext using a Caesar shift cipher.

    Steps per character (matches the 'Algorithm Visualization' slide):
    1. Char -> ASCII value               (ord)
    2. Subtract the alphabet base         (-> 0-25 range)
    3. Add the key                        (shift)
    4. Modulo 26                          (wrap around the alphabet)
    5. Add the base back                  (-> back into ASCII range)
    6. ASCII value -> Char                (chr)
    """
    key = key % ALPHABET_SIZE
    ciphertext_chars = []

    for char in plaintext:
        if char.isupper():
            shifted = (ord(char) - UPPER_BASE + key) % ALPHABET_SIZE + UPPER_BASE
            ciphertext_chars.append(chr(shifted))
        elif char.islower():
            shifted = (ord(char) - LOWER_BASE + key) % ALPHABET_SIZE + LOWER_BASE
            ciphertext_chars.append(chr(shifted))
        else:
            # Spaces, numbers, punctuation, emojis, etc. -> left untouched
            ciphertext_chars.append(char)

    return "".join(ciphertext_chars)


def decrypt(ciphertext: str, key: int) -> str:
    """
    Decrypts ciphertext using the reverse shift: D(x) = (x - n) % 26.
    Since Caesar cipher is symmetric, decrypting is just encrypting
    with the negative of the same key.
    """
    return encrypt(ciphertext, -key)


def brute_force(ciphertext: str) -> None:
    """
    Bonus: demonstrates WHY Caesar cipher is a 'lockbox, not a vault'
    (see 'The Vulnerability' slide). With only 25 possible keys, every
    shift can be tried instantly.
    """
    print("\n--- Brute Force: All 25 Possible Shifts ---")
    for k in range(1, ALPHABET_SIZE):
        print(f"Key {k:>2}: {decrypt(ciphertext, k)}")


if __name__ == "__main__":
    # Quick self-test matching the slide example: A + shift(3) -> D
    assert encrypt("A", 3) == "D"
    assert decrypt("D", 3) == "A"
    assert encrypt("Y", 3) == "B"  # wrap-around example from slides
    print("Self-tests passed. Run main.py for the interactive tool.")
