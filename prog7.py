def make_table(key):
    key = key.lower().replace('j', 'i')
    seen = ""
    
    for ch in key:
        if ch.isalpha() and ch not in seen:
            seen += ch

    for ch in "abcdefghijklmnopqrstuvwxyz":
        if ch not in seen and ch != 'j':
            seen += ch

    table = []
    for i in range(0, 25, 5):
        table.append(seen[i:i+5])

    return table


def find_pos(table, ch):
    for r in range(5):
        for c in range(5):
            if table[r][c] == ch:
                return r, c


def prepare(msg):
    msg = msg.lower().replace('j', 'i')
    msg = "".join([c for c in msg if c.isalpha()])
    
    res = ""
    i = 0

    while i < len(msg):
        a = msg[i]
        b = ""

        if i+1 < len(msg):
            b = msg[i+1]
            if a == b:
                res += a + 'x'
                i += 1
            else:
                res += a + b
                i += 2
        else:
            res += a + 'x'
            i += 1

    return res


def playfair_enc(msg, key):
    table = make_table(key)
    msg = prepare(msg)
    res = ""

    for i in range(0, len(msg), 2):
        a, b = msg[i], msg[i+1]
        r1, c1 = find_pos(table, a)
        r2, c2 = find_pos(table, b)

        if r1 == r2:
            res += table[r1][(c1+1)%5]
            res += table[r2][(c2+1)%5]

        elif c1 == c2:
            res += table[(r1+1)%5][c1]
            res += table[(r2+1)%5][c2]

        else:
            res += table[r1][c2]
            res += table[r2][c1]

    return res


def playfair_dec(msg, key):
    table = make_table(key)
    res = ""

    for i in range(0, len(msg), 2):
        a, b = msg[i], msg[i+1]
        r1, c1 = find_pos(table, a)
        r2, c2 = find_pos(table, b)

        if r1 == r2:
            res += table[r1][(c1-1)%5]
            res += table[r2][(c2-1)%5]

        elif c1 == c2:
            res += table[(r1-1)%5][c1]
            res += table[(r2-1)%5][c2]

        else:
            res += table[r1][c2]
            res += table[r2][c1]

    return res


# Example
text = "HELLO WORLD"
key = "MONARCHY"

enc = playfair_enc(text, key)
dec = playfair_dec(enc, key)

print("Playfair:")
print("Enc:", enc)
print("Dec:", dec)