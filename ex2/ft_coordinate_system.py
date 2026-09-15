#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_coordinate_system.py                             :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:22:30 by ttezcan            #+#    #+#             #
#   Updated: 2026/09/15 15:15:25 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates: str = input(
            "Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x1_str, y1_str, z1_str = coordinates.split(",")
            x1 = float(x1_str)
            y1 = float(y1_str)
            z1 = float(z1_str)
            return x1, y1, z1
        except Exception:
            print("Invalid syntax")


def second_coordinates() -> tuple[float, float, float]:
    while True:
        coordinates2: str = input(
            "Enter new coordinates as floats in format 'x,y,z': ")
        try:
            list_str: list[str] = coordinates2.split(",")
            for i in list_str:
                float(i)
            return float(list_str[0]), float(list_str[1]), float(list_str[2])
        except Exception:
            print(f"Error on parameter '{i}': could not", end="")
            print(f"convert string to float: '{i}'")


def distance_calculator(coordinates1: tuple[float, float, float],
                        cordinates2: tuple[float, float, float]) -> float:
    i: int = 0
    total: float = 0
    while i < 3:
        total += (coordinates1[i] - cordinates2[i])**2
        i += 1
    return round(math.sqrt(total), 4)


def main() -> None:
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinate")
    first_coordinates: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {first_coordinates}")
    print(f"It includes: X={first_coordinates[0]}, ", end="")
    print(f"Y={first_coordinates[1]}, ", end="")
    print(f"Z={first_coordinates[2]}")
    center_tuple = 0, 0, 0
    distance_to_center: float = distance_calculator(
        center_tuple, first_coordinates)
    print(
        f"Distance to center: {distance_to_center}")
    print()
    print("Get a second set of coordinates")
    second_coordinate = second_coordinates()
    distance_between_two_coordinates: float = distance_calculator(
        first_coordinates, second_coordinate)
    print(
        "Distance between the 2 sets of coordinates: "
        f"{distance_between_two_coordinates}")


if __name__ == "__main__":
    main()
