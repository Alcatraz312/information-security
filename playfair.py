def generate_matrix(key):
    key = key.upper().replace("J", "I")
    seen = set()
    matrix = []

    for char in key:
        if char not in seen and char.isalpha():
            seen.add(char)
            matrix.append(char)

    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":  # J excluded
        if char not in seen:
            seen.add(char)
            matrix.append(char)

    return [matrix[i*5:(i+1)*5] for i in range(5)]


def find_position(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j


def preprocess_text(text):
    text = text.upper().replace("J", "I")
    text = "".join([c for c in text if c.isalpha()])
    
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = ""
        
        if i+1 < len(text):
            b = text[i+1]
        
        if a == b:
            pairs.append(a + "X")
            i += 1
        else:
            if b:
                pairs.append(a + b)
                i += 2
            else:
                pairs.append(a + "X")
                i += 1

    return pairs


def encrypt_playfair(text, key):
    matrix = generate_matrix(key)
    pairs = preprocess_text(text)
    cipher = ""

    for pair in pairs:
        r1, c1 = find_position(matrix, pair[0])
        r2, c2 = find_position(matrix, pair[1])

        if r1 == r2:  # same row
            cipher += matrix[r1][(c1 + 1) % 5]
            cipher += matrix[r2][(c2 + 1) % 5]

        elif c1 == c2:  # same column
            cipher += matrix[(r1 + 1) % 5][c1]
            cipher += matrix[(r2 + 1) % 5][c2]

        else:  # rectangle
            cipher += matrix[r1][c2]
            cipher += matrix[r2][c1]

    return cipher


# Example usage
key = "MONARCHY"
plaintext = "HELLO"

print(encrypt_playfair(plaintext, key))