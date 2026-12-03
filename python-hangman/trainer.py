"""Trainer: Program to drill one word of the book"""
import sys
from vocab import load_entries, pick_entry
from drill import Drill, ExamDrill


def play(word, hint, kind=Drill):
    """Draw one drill of a kind until it ends. True when the word is found"""
    drill = kind(word, hint)
    while not drill.solved() and not drill.failed():
        print(drill)
        try:
            drill.guess(input("Letter: "))
        except ValueError as error:
            print(error)
        print()
    if drill.solved():
        print(f"Well done, the word was {word}")
        return True
    print(f"Out of misses, the word was {word}")
    return False


def main():
    """Session run: a word in vocab once, then it's given score"""
    kind = ExamDrill if sys.argv[1:2] == ["exam"] else Drill
    entries = load_entries("vocab.txt")
    drawn = 0
    found = 0
    try:
        while entries:
            entry = pick_entry(entries)
            entries.remove(entry)
            drawn += 1
            if play(*entry, kind):
                found += 1
            if not entries or input("Another one? (y/n) ") != "y":
                break
            print()
    except (KeyboardInterrupt, EOFError):
        print()
    print(f"Solved {found} of {drawn}")


if __name__ == "__main__":
    main()
