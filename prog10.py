def make_grid(msg, key_len):
    msg = msg.replace(" ", "")
    
    rows = len(msg) // key_len
    if len(msg) % key_len != 0:
        rows += 1
        msg += 'x' * (rows * key_len - len(msg))

    grid = []
    k = 0

    for i in range(rows):
        row = []
        for j in range(key_len):
            row.append(msg[k])
            k += 1
        grid.append(row)

    return grid


def row_enc(msg, key):
    key_len = len(key)
    grid = make_grid(msg, key_len)

    res = ""
    order = sorted(list(enumerate(key)), key=lambda x: x[1])

    for idx, _ in order:
        for row in grid:
            res += row[idx]

    return res


def row_dec(msg, key):
    key_len = len(key)
    rows = len(msg) // key_len

    grid = [['' for _ in range(key_len)] for _ in range(rows)]
    order = sorted(list(enumerate(key)), key=lambda x: x[1])

    k = 0
    for idx, _ in order:
        for i in range(rows):
            grid[i][idx] = msg[k]
            k += 1

    res = ""
    for row in grid:
        res += "".join(row)

    return res


# Example
text = "HELLO WORLD"
key = "3142"

enc = row_enc(text, key)
dec = row_dec(enc, key)

print("Row Transposition:")
print("Enc:", enc)
print("Dec:", dec)