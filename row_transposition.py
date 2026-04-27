def row_transposition_encrypt(plaintext, key):
    plaintext = plaintext.replace(" ", "").upper()
    n = len(key)
    
    # Padding
    while len(plaintext) % n != 0:
        plaintext += 'X'
    
    # Create matrix
    rows = [plaintext[i:i+n] for i in range(0, len(plaintext), n)]
    
    # Pair key with index and sort
    key_order = sorted([(int(k), i) for i, k in enumerate(key)])
    
    ciphertext = ""
    
    # Read columns based on sorted key
    for _, col_index in key_order:
        for row in rows:
            ciphertext += row[col_index]
    
    return ciphertext


# Example usage
plaintext = "ATTACKPOSTPONED"
key = "4312567"

print(row_transposition_encrypt(plaintext, key))