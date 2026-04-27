def caesar_encrypt(text, shift):
    result = ""
    for c in text:
        if c.isalpha():
            result += chr((ord(c.upper()) - 65 + shift) % 26 + 65)
    return result


def row_transposition(text, key):
    n = len(key)
    
    # Padding
    while len(text) % n != 0:
        text += 'X'
    
    rows = [text[i:i+n] for i in range(0, len(text), n)]
    
    # Sort key with indices
    key_order = sorted([(int(k), i) for i, k in enumerate(key)])
    
    cipher = ""
    for _, col in key_order:
        for row in rows:
            cipher += row[col]
    
    return cipher


def product_cipher_encrypt(plaintext, shift, key):
    # Step 1: substitution
    substituted = caesar_encrypt(plaintext, shift)
    
    # Step 2: transposition
    cipher = row_transposition(substituted, key)
    
    return cipher


# Example usage
plaintext = "HELLOWORLD"
shift = 3
key = "3142"

print(product_cipher_encrypt(plaintext, shift, key))