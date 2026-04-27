def caesar_encrypt(text, shift):
    result = ""
    
    for char in text:
        if char.isalpha():
            # Preserve case
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char  # keep spaces, punctuation

    return result


def caesar_decrypt(ciphertext, shift):
    return caesar_encrypt(ciphertext, -shift)


# Example usage
plaintext = "HELLO WORLD"
shift = 3

cipher = caesar_encrypt(plaintext, shift)
print("Ciphertext:", cipher)

decrypted = caesar_decrypt(cipher, shift)
print("Decrypted:", decrypted)