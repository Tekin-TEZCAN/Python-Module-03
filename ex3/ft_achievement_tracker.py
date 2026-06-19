#!/usr/bin/env python3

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
    union: set = set.union(Alice, Bob, Charlie, Dylan)
    intersection: set = set.intersection(Alice, Bob, Charlie, Dylan)
    achievement_set: set[str] = set(achievement_list)
    print(f"All distinct achievements: {union}\n")
    print(
        f"Common achievements: {intersection}\n")
    print(
        "Only Alice has: "
        f"{set.difference(Alice, set.union(Bob, Charlie, Dylan))}")
    print(
        "Only Bob has:"
        f"{set.difference(Bob, set.union(Alice, Charlie, Dylan))}")
    print(
        "Only Charlie has:"
        f" {set.difference(Charlie, set.union(Alice, Bob, Dylan))}")
    print(
        "Only Dylan has: "
        f"{set.difference(Dylan, set.union(Alice, Bob, Charlie))}\n")
    print(f"Alice is missing: {set.difference(achievement_set, Alice)}")
    print(f"Bob is missing: {set.difference(achievement_set, Bob)}")
    print(f"Charlie is missing: {set.difference(achievement_set, Charlie)}")
    print(f"Dylan is missing: {set.difference(achievement_set, Dylan)}")


if __name__ == "__main__":
    main()
