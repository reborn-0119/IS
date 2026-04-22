def mono_enc(msg, key):
    res = ""
    for ch in msg:
        if ch.isalpha():
            low = ch.lower()
            new = key[low]
            res += new.upper() if ch.isupper() else new
        else:
            res += ch
    return res


def mono_dec(msg, key):
    rev = {v: k for k, v in key.items()}
    res = ""
    for ch in msg:
        if ch.isalpha():
            low = ch.lower()
            new = rev[low]
            res += new.upper() if ch.isupper() else new
        else:
            res += ch
    return res


# key (simple mapping)
key = {
    'a':'m','b':'n','c':'b','d':'v','e':'c','f':'x','g':'z',
    'h':'l','i':'k','j':'j','k':'h','l':'g','m':'f','n':'d',
    'o':'s','p':'a','q':'p','r':'o','s':'i','t':'u','u':'y',
    'v':'t','w':'r','x':'e','y':'w','z':'q'
}

text = "Hello World"

enc = mono_enc(text, key)
dec = mono_dec(enc, key)

print("Mono:")
print("Enc:", enc)
print("Dec:", dec)