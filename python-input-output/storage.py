"""This file holds the functions the warehouse uses to read and write files."""
import json


def print_file(filename):
    """Print the content of a text file exactly as it is, adding nothing."""
    with open(filename, encoding="utf-8") as file:
        print(file.read(), end="")


def count_lines(filename):
    """Give how many lines a text file holds, the last one included."""
    count = 0
    with open(filename, encoding="utf-8") as file:
        for line in file:
            count += 1
    return count


def print_head(filename, n=0):
    """Print the first n lines of a text file as they are, or all of them."""
    printed = 0
    with open(filename, encoding="utf-8") as file:
        for line in file:
            print(line, end="")
            printed += 1
            if printed == n:
                break


def write_file(filename, text):
    """Write text to a file, replacing its old content, and return its size."""
    with open(filename, "w", encoding="utf-8") as file:
        return file.write(text)


def write_file(filename, text):
    """Write text to a file, replacing its old content, and return its size."""
    with open(filename, "w", encoding="utf-8") as file:
        return file.write(text)


def append_file(filename, text):
    """Add text at the end of a file and return the characters it added."""
    with open(filename, "a", encoding="utf-8") as file:
        return file.write(text)


def read_since(filename, offset=0):
    """Return the text of a file from offset to its end, and the new offset."""
    with open(filename, encoding="utf-8") as file:
        file.seek(offset)
        text = file.read()
        return text, file.tell()


def to_json(data):
    """Return the JSON text that represents data."""
    return json.dumps(data)


def from_json(text):
    """Return the Python data that the JSON text represents."""
    return json.loads(text)


def save_json(data, filename):
    """Save data to a file as JSON, leaving the file alone if that fails."""
    text = to_json(data)
    write_file(filename, text)


def load_json(filename):
    """Return the Python data that a file holding JSON text represents."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)
