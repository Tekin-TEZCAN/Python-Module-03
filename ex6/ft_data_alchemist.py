#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_data_alchemist.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:25:30 by ttezcan            #+#    #+#             #
#   Updated: 2026/07/30 00:04:43 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


import random


def capitalize_names(initial_list_of_all_players: list[str]) -> list[str]:
    all_names_capitalized = [
        i.capitalize() for i in initial_list_of_all_players
    ]
    return all_names_capitalized


def already_capitalize_names(
    initial_list_of_all_players: list[str],
) -> list[str]:
    already_capitalize_names_list = [
        i for i in initial_list_of_all_players if i.capitalize() == i
    ]
    return already_capitalize_names_list


def main() -> None:
    print("=== Game Data Alchemist ===\n")
    initial_list_of_players = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]
    print(f"Initial list of players: {initial_list_of_players}")
    capitalize_names_list = capitalize_names(initial_list_of_players)
    print(f"New list with all names capitalized: {capitalize_names_list}")
    already_capitalize_names_list = already_capitalize_names(
        initial_list_of_players
    )
    print(
        f"New list of capitalized names only: "
        f"{already_capitalize_names_list}\n"
    )
    dictionary = {i: random.randint(1, 1000) for i in capitalize_names_list}
    print(f"Score dict: {dictionary}")
    average = round(
        sum(dictionary[i] for i in capitalize_names_list) / len(dictionary), 2
    )
    print(f"Score average is {average}")
    high_scores = {
        i: dictionary[i] for i in dictionary if dictionary[i] > average
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
