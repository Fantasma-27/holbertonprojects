"""Plot: a square building plot and the map for the surveyor"""
import random
from grid import parse_square, square_name


class Plot:
    """Squares and lines to scan for a square building plot"""

    def __init__(self, size=5):
        """Set the size of a grid of unscanned squares and no line"""
        self.size = size
        self.grid = [["."] * size for _ in range(size)]
        self.lines = []
        self.scans = 0

    def __str__(self):
        """Return the map: the column letters, then one line per row."""
        letters = " ".join(chr(ord("A") + col) for col in range(self.size))
        rows = [
            f"{number} {' '.join(row)}"
            for number, row in enumerate(self.grid, start=1)
        ]
        return "\n".join([f"  {letters}"] + rows)

    def _crossed(self, line, row, col, across):
        """Return the squares a line would cross from a square, in order."""
        if across:
            return [(row, col + step) for step in range(line.length)]
        return [(row + step, col) for step in range(line.length)]

    def fits(self, line, row, col, across):
        """Return True when the line fits there: on the plot, crossing none."""
        squares = self._crossed(line, row, col, across)
        taken = [square for other in self.lines for square in other.squares]
        return all(
            0 <= r < self.size and 0 <= c < self.size and (r, c) not in taken
            for r, c in squares
        )

    def scan(self, text):
        """Scan the square named and give "beep" or "clear" or mapped."""
        row, col = parse_square(text, self.size)
        if self.grid[row][col] != ".":
            raise ValueError(f"already scanned: {square_name(row, col)}")
        self.scans += 1
        for line in self.lines:
            if (row, col) in line.squares:
                line.hits.append((row, col))
                self.grid[row][col] = "#"
                if line.mapped():
                    return f"{line.name} mapped"
                return "beep"
        self.grid[row][col] = "-"
        return "clear"

    def all_mapped(self):
        """Give true when every line under the plot is mapped"""
        return all(line.mapped() for line in self.lines)

    def place_randomly(self, line):
        """Lay a line at a random spot where it fits, or raise ValueError."""
        spots = [
            (row, col, across)
            for row in range(self.size)
            for col in range(self.size)
            for across in (True, False)
            if self.fits(line, row, col, across)
        ]
        if not spots:
            raise ValueError(f"no room for {line.name}")
        row, col, across = random.choice(spots)
        self.place(line, row, col, across)

    def place(self, line, row, col, across):
        """Lay a line from a square, or raise a ValueError if it won't fit."""
        if not self.fits(line, row, col, across):
            raise ValueError(f"{line.name} does not fit there")
        line.squares = self._crossed(line, row, col, across)
        self.lines.append(line)


class Line:
    """A pipe or a cable under the plot in a straight line."""

    def __init__(self, name, length):
        """Set the name, the length, and no squares and no hits yet."""
        self.name = name
        self.length = length
        self.squares = []
        self.hits = []

    def mapped(self):
        """Give True once the scanner beeped on every square it crosses."""
        return bool(self.squares) and all(
            square in self.hits for square in self.squares
        )
