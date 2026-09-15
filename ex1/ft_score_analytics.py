#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_score_analytics.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:22:20 by ttezcan            #+#    #+#             #
#   Updated: 2026/09/15 15:12:27 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    argv_list: list[str] = sys.argv
    if len(argv_list) < 2:
        print("No scores provided. Usage: python3", end="")
        print("ft_score_analytics.py <score1> <score2> ...")
        return
    number_list: list[int] = [0] * (len(argv_list) - 1)
    i: int = 1
    check_exception: bool = False
    while i < len(argv_list):
        try:
            number_list[i - 1] = int(argv_list[i])
            i += 1
        except Exception:
            print(f"Invalid parameter: '{argv_list[i]}'")
            check_exception = True
            i += 1
    if check_exception:
        print("No scores provided. Usage: python3", end="")
        print("ft_score_analytics.py <score1> <score2> ...")
        return
    length_number_list = len(number_list)
    sum_number_list: int = sum(number_list)
    average_number_list: float = sum_number_list/length_number_list
    print(f"Score processed: {number_list}")
    print(f"Total players: {length_number_list}")
    print(f"Total score: {sum_number_list}")
    print(f"Average score: {average_number_list}")
    print(f"High score: {max(number_list)}")
    print(f"Low score: {min(number_list)}")
    print(f"Score range: {max(number_list) - min(number_list)}")


if __name__ == "__main__":
    main()
