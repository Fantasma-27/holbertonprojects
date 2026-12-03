"""The Item class, one kind of goods kept on the shelves."""
from storage import load_json, save_json


class Item:
    """One kind of goods on the shelves, with a name, quantity and price."""

    def __init__(self, name, quantity, price):
        """Set the name, the quantity and the unit price of the item."""
        self.name = name
        self.quantity = quantity
        self.price = price

    def to_dict(self, fields=None):
        """Give a new dictionary that holds every attribute of the item."""
        if fields is None:
            return dict(self.__dict__)
        return {
            key: value for key, value in self.__dict__.items()
            if key in fields
        }

    @classmethod
    def from_dict(cls, data):
        """Build an item from a dictionary similar to the one bu to_dict"""
        item = cls(data["name"], data["quantity"], data["price"])
        for key, value in data.items():
            setattr(item, key, value)
        return item


def save_items(items, filename):
    """save a list of items to a file that has JSON list of dictionaries"""
    save_json([item.to_dict() for item in items], filename)


def load_items(filename):
    """Give the list of items daved in a JSON, file in the saved order"""
    return [Item.from_dict(data) for data in load_json(filename)]
