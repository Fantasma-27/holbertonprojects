"""The plot for the battleship game"""


def square_name(row, col):
    """Give the name of the square: order is column then row"""
    return f"{chr(ord('A') + col)}{row + 1}"


def parse_square(text, size=5):
    """Read a square name and give its row and column from 0"""
    name = text.strip()
    letter, digits = name[:1], name[1:]
    if (
        not ("A" <= letter <= "Z" or "a" <= letter <= "z")
        or not digits.isdecimal()
    ):
        raise ValueError(f"no such square: {name}")
    col = ord(letter.upper()) - ord("A")
    row = int(digits) - 1
    if not (0 <= col < size and 0 <= row < size):
        raise ValueError(f"no such square: {name}")
    return (row, col)
