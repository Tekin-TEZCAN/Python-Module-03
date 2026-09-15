#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_inventory_system.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:25:23 by ttezcan            #+#    #+#             #
#   Updated: 2026/09/15 16:40:12 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


import sys


def main() -> None:
    argv_list: list[str] = sys.argv[1:]
    print("=== Inventory System Analysis ===")
    i: int = 0
    dictionary: dict[str, int] = {}
    while i < len(argv_list):
        try:
            if argv_list[i].split(":")[0] not in dictionary.keys():
                dictionary.update(
                    {
                        str(argv_list[i].split(":")[0]): int(
                            argv_list[i].split(":")[1]
                        )
                    }
                )
            else:
                print(
                    f"Redundant item '{argv_list[i].split(':')[0]}'"
                    " - discarding"
                )
            i += 1

        except ValueError:
            print(
                f"Quantity error for '{argv_list[i].split(':')[0]}':"
                " invalid literal for int() with base 10: "
                f"'{argv_list[i].split(':')[1]}'"
            )
            i += 1

        except Exception:
            print(f"Error - invalid parameter '{argv_list[i]}'")
            i += 1

    key_list = list(dictionary.keys())
    print(f"Got inventory: {dictionary}")
    print(f"Item list: {list(dictionary.keys())}")
    print(
        f"Total quantitiy of the {len(dictionary.keys())}"
        f" items: {sum(dictionary.values())}"
    )
    for _ in dictionary:
        item_average = round(100 * dictionary[_] / sum(dictionary.values()), 1)
        print(f"Item {i} represents {item_average}%")

    try:
        maximum = key_list[0]
        minimum = key_list[0]
        for key in key_list:
            if dictionary[maximum] < dictionary[key]:
                maximum = key
            elif dictionary[minimum] > dictionary[key]:
                minimum = key
        print(
            f"Item most abundant: {maximum} with quantity"
            f" {dictionary[maximum]}")
        print(
            f"Item least abundant: {minimum} with quantity"
            f" {dictionary[minimum]}"
        )
        dictionary.update({"magic_item": 1})
        print(f"Updated inventory: {dictionary}")
    except IndexError as ie:
        print(ie)


if __name__ == "__main__":
    main()
