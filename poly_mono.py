# ─────────────────────────────────────────────
#  MONOALPHABETIC CIPHER  (Caesar Cipher)
# ─────────────────────────────────────────────

def caesar_encrypt(text, shift):
    result = []
    for ch in text.upper():
        if ch.isalpha():
            result.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
        else:
            result.append(ch)
    return ''.join(result)

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)   # decryption = reverse shift


# ─────────────────────────────────────────────
#  POLYALPHABETIC CIPHER  (Vigenère Cipher)
# ─────────────────────────────────────────────

def vigenere_encrypt(text, key):
    result = []
    key = key.upper()
    key_index = 0

    for ch in text.upper():
        if ch.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            result.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
            key_index += 1           # advance key only for letters
        else:
            result.append(ch)
    return ''.join(result)

def vigenere_decrypt(text, key):
    result = []
    key = key.upper()
    key_index = 0

    for ch in text.upper():
        if ch.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            result.append(chr((ord(ch) - ord('A') - shift) % 26 + ord('A')))
            key_index += 1
        else:
            result.append(ch)
    return ''.join(result)


# ─────────────────────────────────────────────
#  DEMO
# ─────────────────────────────────────────────

message = "HELLO WORLD"
print("Original :", message)

# Monoalphabetic
enc_mono = caesar_encrypt(message, shift=3)
dec_mono = caesar_decrypt(enc_mono, shift=3)
print("\n── Monoalphabetic (Caesar, shift=3) ──")
print("Encrypted:", enc_mono)
print("Decrypted:", dec_mono)

# Polyalphabetic
enc_poly = vigenere_encrypt(message, key="KEY")
dec_poly = vigenere_decrypt(enc_poly, key="KEY")
print("\n── Polyalphabetic (Vigenère, key='KEY') ──")
print("Encrypted:", enc_poly)
print("Decrypted:", dec_poly)