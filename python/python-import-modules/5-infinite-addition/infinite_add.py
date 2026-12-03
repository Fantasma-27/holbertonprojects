import sys

if __name__ == "__main__":
    sums = 0
    for arg in sys.argv[1:]:
        sums += int(arg)
    print(sums)
