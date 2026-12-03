import sys

if __name__ == "__main__":
    args = sys.argv[1:]
    count = len(args)
    word = "argument" if count == 1 else "arguments"
    ending = "." if count == 0 else ":"
    print(f"{count} {word}{ending}")
    for position, arg in enumerate(args, 1):
        print(f"{position}: {arg}")
