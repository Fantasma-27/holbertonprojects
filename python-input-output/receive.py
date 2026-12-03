"""Record the units received at the dock into the stock kept in stock.json."""
import sys
from storage import load_json, save_json


def receive(names):
    """Add one unit to the stock for each name given and save the stock."""
    try:
        stock = load_json("stock.json")
    except FileNotFoundError:
        stock = {}
    for name in names:
        stock[name] = stock.get(name, 0) + 1
    save_json(stock, "stock.json")


if __name__ == "__main__":
    receive(sys.argv[1:])
