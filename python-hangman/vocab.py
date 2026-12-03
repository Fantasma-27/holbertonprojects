"""Read the vocabulary book and draw words from it."""
import random


def load_entries(filename):
    """Return the (word, hint) entries of a vocabulary book, in file order."""
    entries = []
    with open(filename, encoding="utf-8") as file:
        for line in file:
            word, colon, hint = line.partition(":")
            word = word.strip().lower()
            hint = hint.strip()
            if colon and word and hint:
                entries.append((word, hint))
    return entries


def pick_entry(entries):
    """Return one entry of the list drawn at random, or None if it is empty."""
    if not entries:
        return None
    return random.choice(entries)
