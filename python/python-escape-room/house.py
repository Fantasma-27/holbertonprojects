"""The structure of the escape room"""
import json


class Door:
    """A door that leads to another room and may be locked"""

    def __init__(self, to):
        """create the room behind the unocked door"""
        self.to = to
        self.locked = False

    def through(self):
        """Show the room after the door or error if room is locked"""
        if self.locked:
            raise ValueError("the door is locked")
        return self.to

    def unlock(self, item):
        """Give False: a plain door has no lock that an item could open"""
        return False

    def solve(self, word):
        """Show false for a plain door that has no riddle to answer"""
        return False


class RiddleDoor(Door):
    """A door that stays locked until someone says the answer"""

    def __init__(self, to, answer):
        """Set up the door as a Door, add its answer and lock it"""
        super().__init__(to)
        self.answer = answer
        self.locked = True

    def solve(self, word):
        """Unlock on the answer, in any case, and show True, else False"""
        if self.locked and word.lower() == self.answer.lower():
            self.locked = False
            return True
        return False


class KeyDoor(Door):
    """A door that stays locked until someone uses its key"""

    def __init__(self, to, key):
        """Set up the door as a Door, then add its key and lock it"""
        super().__init__(to)
        self.key = key
        self.locked = True

    def unlock(self, item):
        """Unlock with the key and return True, else False"""
        if self.locked and item == self.key:
            self.locked = False
            return True
        return False


class Room:
    """A room of the house, with its doors and the items lying in it"""

    def __init__(self, name, description):
        """Set the name and the description, with no exits and no items"""
        self.name = name
        self.description = description
        self.exits = {}
        self.items = {}

    def describe(self):
        """Show what the player sees on entering the room"""
        exits = ", ".join(
            f"{direction} (locked)" if door.locked else direction
            for direction, door in sorted(self.exits.items())
        )
        items = ", ".join(sorted(self.items))
        return (
            f"{self.name.upper()}\n"
            f"{self.description}\n"
            f"Exits: {exits or 'none'}\n"
            f"Items: {items or 'none'}"
        )


class House:
    """Building a house from the plan in the JSON file"""

    def __init__(self, filename):
        """Read the JSON, make the rooms then add the doors"""
        with open(filename, encoding="utf-8") as file:
            plan = json.load(file)
        self.rooms = {}
        for name, data in plan["rooms"].items():
            room = Room(name, data["description"])
            room.items.update(data.get("items", {}))
            self.rooms[name] = room
        self.start = self._find(plan["start"])
        self.way_out = self._find(plan["way_out"])
        for name, data in plan["rooms"].items():
            for direction, exit in data.get("exits", {}).items():
                target = self._find(exit["to"])
                if "key" in exit:
                    door = KeyDoor(target, exit["key"])
                elif "answer" in exit:
                    door = RiddleDoor(target, exit["answer"])
                else:
                    door = Door(target)
                self.rooms[name].exits[direction] = door

    def _find(self, name):
        """Name the room of that name, or raise if the plan lacks it"""
        if name not in self.rooms:
            raise ValueError(f"no such room: {name}")
        return self.rooms[name]

    def solve(self, word):
        """Show False: a plain door has no riddle to answer"""
        return False
