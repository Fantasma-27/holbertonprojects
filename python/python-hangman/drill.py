"""The drill class, one word to find from a hint"""


class Drill:
    """One word to find from a hint with a few wrong letters allowed"""

    def __init__(self, word, hint, max_misses=6):
        """A word, its hint and the wrong guesses allowed and empty record"""
        self.word = word
        self.hint = hint
        self.max_misses = max_misses
        self.misses = 0
        self.tried = []

    def masked(self):
        """Give the word with right char and other as '_' non-letter shown"""
        return "".join(
            letter if not letter.isalpha() or letter in self.tried else '_'
            for letter in self.word
        )

    def guess(self, letter):
        """Test a letter, record, count miss if absent, count found if found"""
        if self.solved() or self.failed():
            raise ValueError("the drill is over")
        letter = letter.lower()
        if len(letter) != 1 or not letter.isalpha():
            raise ValueError("one letter, please")
        if letter in self.tried:
            raise ValueError(f"already tried: {letter}")
        self.tried.append(letter)
        found = letter in self.word
        if not found:
            self.misses += 1
        return found

    def solved(self):
        """True when every letter of the word is found"""
        return all(
            letter in self.tried for letter in self.word if letter.isalpha()
        )

    def failed(self):
        """True when you've run out of misses"""
        return self.misses >= self.max_misses

    def __str__(self):
        """A report: word, hint, letters tried, misses left"""
        tried = ", ".join(sorted(self.tried)) or "-"
        return (
            f"Word: {self.masked()}\n"
            f"Hint: {self.hint}\n"
            f"Tried: {tried}\n"
            f"Misses left: {self.max_misses - self.misses}"
        )


class ExamDrill(Drill):
    """A drill for the exam: x3 misses, no hint"""

    def __init__(self, word, hint):
        """Set the drill as one that allows 3 misses"""
        super().__init__(word, hint, max_misses=3)

    def __str__(self):
        """Give the report of drill without hint"""
        lines = super().__str__().split("\n")
        return "\n".join(
            line for line in lines if not line.startswith("Hint: ")
        )
