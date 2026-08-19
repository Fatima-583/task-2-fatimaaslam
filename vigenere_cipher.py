"""
vigenere_cipher.py
-------------------
DecodeLabs | Cyber Security Project 2 - Bonus Stretch Goal

The conclusion slide challenges interns to go beyond the basic Caesar
cipher by trying "a slightly more complex Vigenere cipher." Unlike
Caesar (a single fixed shift), Vigenere uses a repeating KEYWORD, so
each letter of the plaintext is shifted by a DIFFERENT amount based on
the corresponding letter of the key. This defeats simple frequency
analysis (the exact weakness shown in 'The Vulnerability' slide),
because the same plaintext letter can map to many different ciphertext
letters depending on its position.
"""

ALPHABET_SIZE = 26
UPPER_BASE = ord('A')
LOWER_BASE = ord('a')


def _key_stream(text: str, key: str):
    """Yields one key-letter shift per alphabetic character in `text`,
    reusing the keyword cyclically and skipping non-letters."""
    key = [c.lower() for c in key if c.isalpha()]
    if not key:
        raise ValueError("Vigenere key must contain at least one letter.")
    i = 0
    for char in text:
        if char.isalpha():
            yield ord(key[i % len(key)]) - LOWER_BASE
            i += 1
        else:
            yield None


def encrypt(plaintext: str, key: str) -> str:
    result = []
    for char, shift in zip(plaintext, _key_stream(plaintext, key)):
        if shift is None:
            result.append(char)
        elif char.isupper():
            result.append(chr((ord(char) - UPPER_BASE + shift) % ALPHABET_SIZE + UPPER_BASE))
        else:
            result.append(chr((ord(char) - LOWER_BASE + shift) % ALPHABET_SIZE + LOWER_BASE))
    return "".join(result)


def decrypt(ciphertext: str, key: str) -> str:
    result = []
    for char, shift in zip(ciphertext, _key_stream(ciphertext, key)):
        if shift is None:
            result.append(char)
        elif char.isupper():
            result.append(chr((ord(char) - UPPER_BASE - shift) % ALPHABET_SIZE + UPPER_BASE))
        else:
            result.append(chr((ord(char) - LOWER_BASE - shift) % ALPHABET_SIZE + LOWER_BASE))
    return "".join(result)


if __name__ == "__main__":
    msg = "Attack At Dawn"
    key = "LEMON"
    enc = encrypt(msg, key)
    dec = decrypt(enc, key)
    print(f"Plaintext : {msg}")
    print(f"Key       : {key}")
    print(f"Encrypted : {enc}")
    print(f"Decrypted : {dec}")
    assert dec == msg
