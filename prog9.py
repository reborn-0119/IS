def rail_fence_encrypt(text, rails):
    text = text.replace(" ", "")
    
    if rails == 1:
        return text

    fence = [[] for _ in range(rails)]
    row = 0
    step = 1

    for ch in text:
        fence[row].append(ch)

        if row == 0:
            step = 1
        elif row == rails - 1:
            step = -1

        row += step

    cipher = ""
    for r in fence:
        cipher += "".join(r)

    return cipher


def rail_fence_decrypt(cipher, rails):
    cipher = cipher.replace(" ", "")
    
    if rails == 1:
        return cipher

    pattern = []
    row = 0
    step = 1

    for _ in cipher:
        pattern.append(row)

        if row == 0:
            step = 1
        elif row == rails - 1:
            step = -1

        row += step

    rail_count = [0] * rails
    for r in pattern:
        rail_count[r] += 1

    rails_data = []
    index = 0
    for count in rail_count:
        rails_data.append(list(cipher[index:index + count]))
        index += count

    result = ""
    rail_pos = [0] * rails

    for r in pattern:
        result += rails_data[r][rail_pos[r]]
        rail_pos[r] += 1

    return result


# Example
text = "attackatonce"
rails = 3

enc = rail_fence_encrypt(text, rails)
dec = rail_fence_decrypt(enc, rails)

print("Original Text:", text)
print("Encrypted Text:", enc)
print("Decrypted Text:", dec)