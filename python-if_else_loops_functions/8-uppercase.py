#!/usr/bin/python3
def uppercase(str):
    """Print a string in uppercase followed by a new line."""
    for c in str:
        code = ord(c)
        if code >= 97 and code <= 122:
            code = code - 32
        print("{}".format(chr(code)), end="")
    print("")
