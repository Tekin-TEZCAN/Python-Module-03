#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_achievement_tracker.py                           :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:22:35 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:22:40 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import random


def gen_player_achievements(achievement_list: list[str]) -> set[str]:
    length: int = len(achievement_list)
    return set(random.sample(achievement_list, k=random.randint(5, length)))


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    achievement_list: list[str] = ['Crafting Genius',
                                   'Strategist',
                                   'World Savior',
                                   'Speed Runner',
                                   'Survivor',
                                   'Master Explorer',
                                   'Treasure Hunter',
                                   'Unstoppable',
                                   'First Steps',
                                   'Collector Supreme',
                                   'Untouchable',
                                   'Sharp Mind',
                                   'Boss Slayer',
                                   'Hidden Path Finder']

    Alice: set[str] = gen_player_achievements(achievement_list)
    Bob: set[str] = gen_player_achievements(achievement_list)
    Charlie: set[str] = gen_player_achievements(achievement_list)
    Dylan: set[str] = gen_player_achievements(achievement_list)
    print(f"Player Alice: {Alice}")
    print(f"Player Bob: {Bob}")
    print(f"Player Charlie: {Charlie}")
    print(f"Player Dylan: {Dylan}\n")
    union: set[str] = set.union(Alice, Bob, Charlie, Dylan)
    intersection: set[str] = set.intersection(Alice, Bob, Charlie, Dylan)
    achievement_set: set[str] = set(achievement_list)
    print(f"All distinct achievements: {union}\n")
    print(
        f"Common achievements: {intersection}\n")
    only_alice: set[str] = Alice.difference(Bob.union(Charlie, Dylan))
    only_bob: set[str] = Bob.difference(Alice.union(Charlie, Dylan))
    only_charlie: set[str] = Charlie.difference(Alice.union(Bob, Dylan))
    only_dylan: set[str] = Dylan.difference(Alice.union(Bob, Charlie))
    print(
        "Only Alice has: "
        f"{only_alice}")
    print(
        "Only Bob has: "
        f"{only_bob}")
    print(
        "Only Charlie has:"
        f" {only_charlie}")
    print(
        "Only Dylan has: "
        f"{only_dylan}\n")
    print(f"Alice is missing: {set.difference(achievement_set, Alice)}")
    print(f"Bob is missing: {set.difference(achievement_set, Bob)}")
    print(f"Charlie is missing: {set.difference(achievement_set, Charlie)}")
    print(f"Dylan is missing: {set.difference(achievement_set, Dylan)}")


if __name__ == "__main__":
    main()
