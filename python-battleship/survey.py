"""The survey program: a surveyor maps the lines buried under a plot."""
import sys
from datetime import date

from plot import Line, Plot
from crew import Surveyor, Robot


def survey(surveyor):
    """Survey a new plot until every line is mapped, return the scans done."""
    plot = Plot()
    for name, length in (
        ("water main", 4),
        ("gas pipe", 3),
        ("power cable", 2),
    ):
        plot.place_randomly(Line(name, length))
    while not plot.all_mapped():
        print(plot)
        try:
            print(plot.scan(surveyor.choose(plot)))
        except ValueError as error:
            print(error)
        print()
    print(plot)
    print(f"Plot mapped in {plot.scans} scans")
    with open("survey_log.txt", "a", encoding="utf-8") as log:
        log.write(f"{date.today()} {surveyor.name} {plot.scans} scans\n")
    return plot.scans


def pick_surveyor(args):
    """give a robot when the first attempt is robot else give surveyor"""
    if args[:1] == ["robot"]:
        return Robot()
    return Surveyor()


def show_log():
    """Print the survey log as the file holds it or say there is none"""
    try:
        with open("survey_log.txt", encoding="utf-8") as log:
            text = log.read()
    except FileNotFoundError:
        text = ""
    if text:
        print(text, end="")
    else:
        print("No surveys yet")


def main():
    """Run a survey with a surveyor who asks the person at the keyboard."""
    surveyor = pick_surveyor(sys.argv[1:])
    while True:
        print("1. New survey")
        print("2. Survey log")
        print("3. Quit")
        choice = input("Choice: ")
        if choice == "3":
            print("Bye")
            return
        if choice == "1":
            survey(surveyor)
        elif choice == "2":
            show_log()
        else:
            print("Pick 1, 2 or 3")
        print()


if __name__ == "__main__":
    main()
