import numpy as np

def text_to_numbers(text):
    return [ord(c) - ord('A') for c in text]

def numbers_to_text(nums):
    return ''.join(chr(n % 26 + ord('A')) for n in nums)

def hill_encrypt(plaintext, key_matrix):
    plaintext = plaintext.upper().replace(" ", "")
    
    # Padding if odd length
    if len(plaintext) % 2 != 0:
        plaintext += 'X'
    
    key = np.array(key_matrix)
    ciphertext = ""

    for i in range(0, len(plaintext), 2):
        pair = plaintext[i:i+2]
        vector = np.array(text_to_numbers(pair))
        
        result = np.dot(key, vector) % 26
        ciphertext += numbers_to_text(result)

    return ciphertext


# Example usage
key = [[3, 3],
       [2, 5]]

plaintext = "HELLO"

print(hill_encrypt(plaintext, key))