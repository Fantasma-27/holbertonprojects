"""Surveyor: who choose the next square to scan on a plot."""
import random

from grid import square_name


class Surveyor:
    """A surveyor who asks the person at the keyboard for the next square."""

    name = "surveyor"

    def choose(self, plot):
        """Ask for a square and return what was typed, as it was typed."""
        return input("Square: ")


class Robot(Surveyor):
    """A surveyor who draws a square at random among those not scanned."""

    name = "robot"

    def choose(self, plot):
        """Draw a square not scanned yet, print it and return its name."""
        names = [
            square_name(row, col)
            for row, squares in enumerate(plot.grid)
            for col, square in enumerate(squares)
            if square == "."
        ]
        name = random.choice(names)
        print(f"Square: {name}")
        return name
