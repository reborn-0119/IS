def poly_enc(msg, key):
    res = ""
    j = 0

    for ch in msg:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[j % len(key)].lower()) - ord('a')

            new = chr((ord(ch) - base + shift) % 26 + base)
            res += new
            j += 1
        else:
            res += ch

    return res


def poly_dec(msg, key):
    res = ""
    j = 0

    for ch in msg:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[j % len(key)].lower()) - ord('a')

            new = chr((ord(ch) - base - shift) % 26 + base)
            res += new
            j += 1
        else:
            res += ch

    return res


text = "Hello World"
key = "lemon"

enc = poly_enc(text, key)
dec = poly_dec(enc, key)

print("\nPoly:")
print("Enc:", enc)
print("Dec:", dec)