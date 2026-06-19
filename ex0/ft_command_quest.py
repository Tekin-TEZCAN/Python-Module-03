#!/usr/bin/env python3
import sys


def main() -> None:
    argv_list: list[str] = sys.argv
    print("=== Command Quest ===")
    print(f"Program name: {argv_list[0]}")
    length: int = len(argv_list)
    i: int = 1
    if length == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {length - 1}")
        while i < length:
            print(f"Argument {i}: {argv_list[i]}")
            i += 1
    print(f"Total arguments: {length}")


if __name__ == "__main__":
    print(type(sys.argv))
    main()
