#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_data_stream.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:25:26 by ttezcan            #+#    #+#             #
#   Updated: 2026/07/30 00:03:53 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players_list: list[str] = ["alice", "bob", "charlie", "dylan"]
    actions_list: list[str] = [
        "run",
        "eat",
        "sleep",
        "grab",
        "move",
        "climb",
        "swim",
        "release",
        "use",
    ]
    while True:
        yield (random.choice(players_list), random.choice(actions_list))


def find_index(
    ten_event_list: list[tuple[str, str]], tuple_elemant: tuple[str, str]
) -> int:
    length = len(ten_event_list)
    i = 0
    while i < length:
        if ten_event_list[i] == tuple_elemant:
            return i
        i += 1
    return 0


def consume_event(
    ten_event_list: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    while len(ten_event_list) > 0:
        random_element: tuple[str, str] = random.choice(ten_event_list)
        x = find_index(ten_event_list, random_element)
        del ten_event_list[x]
        yield random_element


def main() -> None:
    print("=== Game Data Stream Processor ===")
    generator = gen_event()
    for i in range(1000):
        event = next(generator)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")
    ten_event_list: list[tuple[str, str]] = []
    for i in range(10):
        ten_event_list += [next(generator)]
    print(f"Built list of 10 events: {ten_event_list}")
    consume_event_generator = consume_event(ten_event_list)
    for x in consume_event_generator:
        print(f"Got event from list: {x}")
        print(f"Remains in list: {ten_event_list}")


if __name__ == "__main__":
    main()
