#!/usr/bin/env python3

import sys


def find_max(value_list: list) -> int:
    max = -1
    length = len(value_list)
    i = 0
    while i < length:
        if value_list[i] > max:
            max = value_list[i]
        i += 1
    return max


def find_min(value_list: list) -> int:
    min = float('inf')
    length = len(value_list)
    i = 0
    while i < length:
        if value_list[i] < min:
            min = value_list[i]
        i += 1
    return min


def main() -> None:
    argv_list: list[str] = sys.argv[1:]
    print("=== Inventory System Analysis ===")
    i: int = 0
    dictionary: dict = {}
    while i < len(argv_list):
        try:
            if argv_list[i].split(":")[0] not in dictionary.keys():
                dictionary.update({str(argv_list[i].split(":")[0]): int(argv_list[i].split(":")[1])
                                   })
            else:
                print(
                    f"Redundant item '{argv_list[i].split(':')[0]}' - discarding")
            i += 1

        except ValueError:
            print(
                f"Quantity error for '{argv_list[i].split(':')[0]}': invalid literal for int() with base 10: '{argv_list[i].split(':')[1]}'")
            i += 1

        except Exception:
            print(f"Error - invalid parameter '{argv_list[i]}'")
            i += 1

    key_list = list(dictionary.keys())
    print(f"Got inventory: {dictionary}")
    print(f"Item list: {list(dictionary.keys())}")
    print(
        f"Total quantitiy of the {len(dictionary.keys())} items: {sum(dictionary.values())}")
    print(
        f"Item sword represents {round(100 * dictionary['sword']/sum(dictionary.values()),1)}%")
    print(
        f"Item potion represents {round(100 * dictionary['potion']/sum(dictionary.values()),1)}%")
    print(
        f"Item shield represents {round(100 * dictionary['shield']/sum(dictionary.values()),1)}%")
    print(
        f"Item armor represents {round(100 * dictionary['armor']/sum(dictionary.values()),1)}%")
    print(
        f"Item helmet represents {round(100 * dictionary['helmet']/sum(dictionary.values()),1)}%")

    maximum = key_list[0]
    minimum = key_list[0]
    for key in key_list:
        if dictionary[maximum] < dictionary[key]:
            maximum = key
        elif dictionary[minimum] > dictionary[key]:
            minimum = key
    print(f"Item most abundant: {maximum} with quantity {dictionary[maximum]}")
    print(
        f"Item least abundant: {minimum} with quantity {dictionary[minimum]}")
    dictionary.update({'magic_item': 1})
    print(f"Updated inventory: {dictionary}")


if __name__ == "__main__":
    main()
