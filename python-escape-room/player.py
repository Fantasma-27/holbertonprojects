"""The player of the escape game, who walks the house and carries items"""


class Player:
    """The person trying to get out: they stand in a room and carry items"""

    def __init__(self, room):
        """Create the room they stand in, no items carried and no moves made"""
        self.room = room
        self.inventory = {}
        self.moves = 0

    def take(self, item):
        """Move an item from the room to the inventory, raise if absent"""
        if item not in self.room.items:
            raise ValueError(f"no {item} here")
        self.inventory[item] = self.room.items.pop(item)
        return f"taken: {item}"

    def drop(self, item):
        """Move an item from the inventory to the room, raise if absent"""
        if item not in self.inventory:
            raise ValueError(f"you have no {item}")
        self.room.items[item] = self.inventory.pop(item)
        return f"dropped: {item}"

    def examine(self, item):
        """Give the description of an item carried or laying in the room"""
        if item in self.inventory:
            return self.inventory[item]
        if item in self.room.items:
            return self.room.items[item]
        raise ValueError(f"no {item} here")

    def bag(self):
        """Give what the player carries, in sentence form"""
        if not self.inventory:
            return "You carry nothing"
        return f"You carry: {', '.join(sorted(self.inventory))}"

    def go(self, direction):
        """Walk through the door and give the new rooms text"""
        if direction not in self.room.exits:
            raise ValueError(f"no way {direction}")
        self.room = self.room.exits[direction].through()
        self.moves += 1
        return self.room.describe()

    def use(self, item):
        """Try a carried item on every door of the room."""
        if item not in self.inventory:
            raise ValueError(f"you have no {item}")
        opened = [
            direction
            for direction, door in sorted(self.room.exits.items())
            if door.unlock(item)
        ]
        if opened:
            return f"unlocked: {', '.join(opened)}"
        return "nothing happens"

    def say(self, word):
        """Say a word to every door of the room."""
        opened = [
            direction
            for direction, door in sorted(self.room.exits.items())
            if door.solve(word)
        ]
        if opened:
            return f"unlocked: {', '.join(opened)}"
        return "nothing happens"
