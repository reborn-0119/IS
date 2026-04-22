def make_grid(msg, cols):
    msg = msg.replace(" ", "")
    
    rows = len(msg) // cols
    if len(msg) % cols != 0:
        rows += 1
        msg += 'x' * (rows * cols - len(msg))

    grid = []
    k = 0

    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(msg[k])
            k += 1
        grid.append(row)

    return grid


def row_enc(msg, key):
    cols = len(key)
    grid = make_grid(msg, cols)

    order = sorted(list(enumerate(key)), key=lambda x: x[1])
    res = ""

    for idx, _ in order:
        for row in grid:
            res += row[idx]

    return res


def row_dec(msg, key):
    cols = len(key)
    rows = len(msg) // cols

    grid = [['' for _ in range(cols)] for _ in range(rows)]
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


# Product Cipher = apply transposition twice
def prod_enc(msg, key1, key2):
    step1 = row_enc(msg, key1)
    step2 = row_enc(step1, key2)
    return step2


def prod_dec(msg, key1, key2):
    step1 = row_dec(msg, key2)
    step2 = row_dec(step1, key1)
    return step2


# Example
text = "HELLO WORLD"
k1 = "3142"
k2 = "2413"

enc = prod_enc(text, k1, k2)
dec = prod_dec(enc, k1, k2)

print("Product Cipher:")
print("Enc:", enc)
print("Dec:", dec)