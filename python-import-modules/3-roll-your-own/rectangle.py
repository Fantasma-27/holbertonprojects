def area(width, height):
    return width * height


def perimeter(width, height):
    return 2 * (width + height)


if __name__ == "__main__":
    width = 3
    height = 4
    print(f"{width} x {height}: area {area(width, height)}, "
          f"perimeter {perimeter(width, height)}")
