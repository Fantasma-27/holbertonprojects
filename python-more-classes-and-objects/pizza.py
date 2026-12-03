"""This file holds the Pizza class, a pizza with a size in centimetres."""


class Pizza:
    """A pizza is a round dish and it's size is measured in centimetres."""

    made = 0
    base_price = 8
    topping_price = 2
    menu = {
        "margherita": ("tomato", "mozzarella"),
        "marinara": ("tomato", "garlic", "oregano"),
        "diavola": ("tomato", "mozzarella", "salami"),
        "hawaiian": ("tomato", "pineapple", "ham"),
    }

    def __init__(self, size=30, toppings=()):
        """Make a pizza with a round size, checked by the size property."""
        self.size = size
        self.__toppings = []
        for topping in toppings:
            self.add(topping)
        Pizza.made += 1

    @property
    def size(self):
        """Give the size of the pizza in centimetres."""
        return self.__size

    @property
    def toppings(self):
        """Give the topings as a tuple, in the order we added them"""
        return tuple(self.__toppings)

    @size.setter
    def size(self, value):
        """Check the size is an integer from 20 to 50 and store it."""
        if type(value) is not int:
            raise TypeError("size must be an integer")
        if value < 20 or value > 50:
            raise ValueError("size must be between 20 and 50")
        self.__size = value

    def add(self, topping):
        """Add a topping on the pizza once, after checking it"""
        if type(topping) is not str:
            raise TypeError("topping must be a string")
        if topping in self.__toppings:
            raise ValueError(f"{topping} is already on the pizza")
        self.__toppings.append(topping)

    def remove(self, topping):
        """If a topping is on the pizza, take it off."""
        if topping not in self.__toppings:
            raise ValueError(f"no {topping} on this pizza")
        self.__toppings.remove(topping)

    def __str__(self):
        """"Describe the pizza to the customer in size and toppings"""
        if not self.__toppings:
            return f"{self.size} cm plain pizza"
        return f"{self.size} cm pizza with {', '.join(self.__toppings)}"

    def price(self):
        """Give the base price and the price of every topping"""
        return self.base_price + self.topping_price * len(self.__toppings)

    def __repr__(self):
        """Give the call that builds a pizza like this one"""
        return f"Pizza({self.size}, {self.__toppings})"

    @classmethod
    def margherita(cls, size=30):
        """Return a new pizza of this size with tomato and mozzarella."""
        return cls(size, ["tomato", "mozzarella"])

    @classmethod
    def from_menu(cls, name, size=30):
        """Give a new pizza of this size, made as the menu lists it."""
        if name not in cls.menu:
            raise ValueError(f"{name} is not on the menu")
        return cls(size, cls.menu[name])

    @staticmethod
    def bigger(first, second):
        """Give the bigger of two pizzas, the first one on a tie."""
        if not isinstance(first, Pizza):
            raise TypeError("first must be a Pizza")
        if not isinstance(second, Pizza):
            raise TypeError("second must be a Pizza")
        if second.size > first.size:
            return second
        return first

    @classmethod
    def from_order(cls, order):
        """Give the pizza a phone order line asks for."""
        size_text, _, rest = order.partition(":")
        try:
            size = int(size_text)
        except ValueError:
            raise ValueError(f"bad order: {order}") from None
        toppings = [t.strip() for t in rest.split(",") if t.strip()]
        return cls(size, toppings)
