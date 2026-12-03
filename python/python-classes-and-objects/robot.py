"""This file is going to hold the robot project."""


class Robot:
    """A robot is a machine \
built to carry out a series of actions automatically"""

    def __init__(self, name, battery=100, position=(0, 0)):
        """A robot created with this name and battery percentage."""
        if type(name) is not str:
            raise TypeError("name must be a string")
        self.name = name
        self.battery = battery
        self.position = position

    @property
    def battery(self):
        """The battery level of the robot"""
        return self.__battery

    @battery.setter
    def battery(self, value):
        """Check the battery percent and store in a private attribute"""
        if type(value) is not int:
            raise TypeError("battery must be an integer")
        if value < 0 or value > 100:
            raise ValueError("battery must be between 0 and 100")
        self.__battery = value

    @property
    def position(self):
        """The position of the robot on the grid, an (x, y) tuple."""
        return self.__position

    @position.setter
    def position(self, value):
        """What's the position in a tuple of 2 ints and store it."""
        if (type(value) is not tuple or len(value) != 2
                or type(value[0]) is not int or type(value[1]) is not int):
            raise TypeError("position must be a tuple of 2 integers")
        self.__position = value

    def report(self):
        """The name and the battery level of the robot."""
        return f"{self.name}: {self.__battery}%"

    def describe(self):
        """Every attribute of the robot, sorted by name."""
        for key in sorted(self.__dict__):
            print(f"{key}: {self.__dict__[key]}")

    def status(self):
        """Return full, ok or low depending on the battery level."""
        if self.__battery == 100:
            return "full"
        if self.__battery < 20:
            return "low"
        return "ok"

    def charge(self, amount):
        """Add amount to the battery, up to 100, and return the new level."""
        if type(amount) is not int:
            raise TypeError("amount must be an integer")
        if amount < 0:
            raise ValueError("amount must be >= 0")
        self.battery = min(100, self.battery + amount)
        return self.battery

    def drain(self, amount):
        """Get the amount from the battery and return the new battery level."""
        if type(amount) is not int:
            raise TypeError("amount must be an integer")
        if amount < 0:
            raise ValueError("amount must be >= 0")
        if amount > self.battery:
            raise ValueError("not enough battery")
        self.battery = self.battery - amount
        return self.battery

    def print_bar(self):
        """Give the battery as a bar of ten cells, one # per ten points."""
        full = self.battery // 10
        print(f"[{'#' * full}{'.' * (10 - full)}]")

    def move(self, dx, dy):
        """Change position by dx and dy, cost is one battery point a step."""
        if type(dx) is not int or type(dy) is not int:
            raise TypeError("dx and dy must be integers")
        cost = abs(dx) + abs(dy)
        if cost > self.battery:
            raise ValueError("not enough battery")
        x, y = self.position
        self.battery = self.battery - cost
        self.position = (x + dx, y + dy)
        return self.position
