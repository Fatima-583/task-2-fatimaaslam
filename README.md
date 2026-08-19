# Cyber Security — Project 2: Basic Encryption & Decryption
**DecodeLabs Industrial Training Kit | Batch 2026**

## Goal
Implement a simple, reversible encryption/decryption technique to
demonstrate the fundamentals of data confidentiality — protecting data
"in transit" through mathematical and programmatic logic rather than
static walls.

## Files
| File | Purpose |
|---|---|
| `caesar_cipher.py` | Core requirement. Encrypt/decrypt using the Caesar (shift) cipher, plus a brute-force demo of its weakness. |
| `vigenere_cipher.py` | Bonus stretch goal (from the conclusion slide). A keyword-based polyalphabetic cipher that resists frequency analysis. |
| `main.py` | Interactive CLI that ties everything together and auto-validates decryption. |

## How to run
```bash
python3 main.py
```
Then choose an option from the menu and follow the prompts.

## How it works (the IPO Model)
```
INPUT (Plaintext) -> PROCESS (Algorithm + Key) -> OUTPUT (Ciphertext)
```

**Encryption:** `E(x) = (x + n) % 26`
**Decryption:** `D(x) = (x - n) % 26`

Where `x` = a letter's position in the alphabet (A=0…Z=25) and `n` = the
shift key. Because the *same* key both encrypts and decrypts, Caesar
cipher is a **symmetric** cipher.

### Step by step (matches the "Algorithm Visualization" slide)
For `'A'` with key `3`:
1. `'A'` → ASCII `65` (`ord`)
2. Subtract base: `65 - 65 = 0`
3. Add key: `0 + 3 = 3`
4. Modulo 26: `3 % 26 = 3`
5. Add base back: `3 + 65 = 68`
6. ASCII `68` → `'D'` (`chr`)

### Edge cases handled
- Uppercase and lowercase are shifted independently; case is preserved.
- Spaces, digits, punctuation, and emoji pass through unchanged.
- Shift keys are normalized with `% 26`, so keys like `29` or `-3` still work.

## Why Caesar cipher isn't enough (and what comes next)
As the slides note, Caesar cipher is a **lockbox, not a vault**:
- Only 25 possible keys → instantly brute-forceable (`brute_force()` in
  `caesar_cipher.py` demonstrates this live).
- It preserves the letter-frequency distribution of the original
  language, so frequency analysis breaks it easily.

The bonus `vigenere_cipher.py` addresses the second weakness by shifting
each letter by a *different* amount (derived from a repeating keyword),
which distorts the frequency pattern. Real-world systems go further
still — modern encryption (e.g. AES-256) uses confusion, diffusion, and
128+-bit keys instead of a simple shift.

## Validation
Both `caesar_cipher.py` and `vigenere_cipher.py` can be run directly for
self-tests:
```bash
python3 caesar_cipher.py
python3 vigenere_cipher.py
```
`main.py` also automatically decrypts every ciphertext it generates and
reports **PASSED/FAILED** so you can confirm correctness without manual
checking.
