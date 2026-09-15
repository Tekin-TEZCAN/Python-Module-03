#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_command_quest.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:21:47 by ttezcan            #+#    #+#             #
#   Updated: 2026/09/15 15:10:22 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import sys


def main() -> None:
    argv_list: list[str] = sys.argv
    print("=== Command Quest ===")
    print(f'Program name: {argv_list[0].split("/")[-1]}')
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
    main()
