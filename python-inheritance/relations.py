"""This file holds the functions that tell how an object and a class relate."""


def is_exactly(obj, a_class):
    """Give True when obj is an instance of exactly a_class, no child."""
    return type(obj) is a_class


def is_a(obj, a_class):
    """Give true when obj is an instance of a_class or \
    of any class that inherits from it otherwise false"""
    return isinstance(obj, a_class)


def descends_from(obj, a_class):
    """True if the class of obj is child of a_class, not a_class itself"""
    return issubclass(type(obj), a_class) and type(obj) is not a_class
