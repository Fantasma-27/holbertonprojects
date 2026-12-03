def uppercase(text):
    for c in text:
        if 122 >= ord(c) >= 97:
            c = chr(ord(c) - 32)
        print(c, end="")
    print()
