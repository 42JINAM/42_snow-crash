import string

ascii_letters = [ord(c) for c in string.ascii_letters + string.digits]

with open("token", "rb") as f:
    encoded = f.read()
    decoded = [c - i for i, c in enumerate(encoded) if (c - i) in ascii_letters]
    decoded = "".join(chr(c) for c in decoded)
    print(decoded, end="")
