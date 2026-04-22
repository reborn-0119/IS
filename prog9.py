def mod_inv(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def mat_inv(key):
    a, b = key[0]
    c, d = key[1]

    det = (a*d - b*c) % 26
    inv_det = mod_inv(det, 26)

    if inv_det is None:
        return None

    inv = [
        [( d * inv_det) % 26, (-b * inv_det) % 26],
        [(-c * inv_det) % 26, ( a * inv_det) % 26]
    ]
    return inv


def hill_enc(msg, key):
    msg = msg.lower().replace(" ", "")
    
    if len(msg) % 2 != 0:
        msg += 'x'

    res = ""

    for i in range(0, len(msg), 2):
        a = ord(msg[i]) - ord('a')
        b = ord(msg[i+1]) - ord('a')

        x = (key[0][0]*a + key[0][1]*b) % 26
        y = (key[1][0]*a + key[1][1]*b) % 26

        res += chr(x + ord('a'))
        res += chr(y + ord('a'))

    return res


def hill_dec(msg, key):
    inv = mat_inv(key)
    if inv is None:
        return "Key not invertible"

    res = ""

    for i in range(0, len(msg), 2):
        a = ord(msg[i]) - ord('a')
        b = ord(msg[i+1]) - ord('a')

        x = (inv[0][0]*a + inv[0][1]*b) % 26
        y = (inv[1][0]*a + inv[1][1]*b) % 26

        res += chr(x + ord('a'))
        res += chr(y + ord('a'))

    return res


# Example
text = "help"
key = [[3, 3],
       [2, 5]]

enc = hill_enc(text, key)
dec = hill_dec(enc, key)

print("Hill:")
print("Enc:", enc)
print("Dec:", dec)