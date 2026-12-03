"""The escape game that reads what the player types and runs it"""
import sys

from house import House
from player import Player

DIRECTIONS = {
    "north": "north", "n": "north",
    "south": "south", "s": "south",
    "east": "east", "e": "east",
    "west": "west", "w": "west",
    "up": "up", "u": "up",
    "down": "down", "d": "down",
}
SHORTCUTS = {"get": "take", "x": "examine", "i": "inventory"}


def parse_command(text):
    """Change what the player typed into a tuple"""
    words = text.lower().split()
    if not words:
        return ("", "")
    if len(words) == 1 and words[0] in DIRECTIONS:
        return ("go", DIRECTIONS[words[0]])
    verb = SHORTCUTS.get(words[0], words[0])
    return (verb, " ".join(words[1:]))


def play(house):
    """Plays game in house to the way out and gives number of moves"""
    player = Player(house.start)
    print(player.room.describe())
    print()
    while player.room is not house.way_out:
        verb, rest = parse_command(input("> "))
        if not verb:
            continue
        try:
            if verb in ("go", "take", "drop", "examine", "use", "say"):
                if rest:
                    print(getattr(player, verb)(rest))
                else:
                    print(f"{verb} what?")
            elif verb == "look":
                print(player.room.describe())
            elif verb == "inventory":
                print(player.bag())
            elif verb == "quit":
                print("Bye")
                return None
            else:
                print(f"I don't know how to {verb}")
        except ValueError as error:
            print(error)
        print()
    unit = "move" if player.moves == 1 else "moves"
    print(f"You escaped in {player.moves} {unit}!")
    return player.moves


def main():
    """Play the house named on the CMD, or JSON by default"""
    filename = sys.argv[1] if len(sys.argv) > 1 else "house.json"
    try:
        house = House(filename)
    except FileNotFoundError:
        print(f"no such house: {filename}")
        sys.exit(1)
    except ValueError as error:
        print(error)
        sys.exit(1)
    play(house)


if __name__ == "__main__":
    main()
