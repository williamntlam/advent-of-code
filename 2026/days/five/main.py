"""

Isn't this a combinatorics problem? I just try every single combination and then 
record all the possible numbers?

First, define the system or the way the buttons work correctly.

Then, try every combination of buttons with at most 3 button presses.

Thought process: Equate each button to an action that I can apply onto a number.
And then from there, I can find all possible combinations of actions that are within
3 button presses.

"""

from itertools import product``
from collections import deque

def part_one():
    def press_button(button, number):
        match button:
            case "[/3]":
                number = int(number) // 3
            case "[7]":
                if number[0] == "0":
                    number = "7"
                else:
                    number = number + "7"
            case "[*9]":
                number = int(number) * 9
            case "[0->1]":
                new_number = ""
                for char in number:
                    if char == "0":
                        new_number += "1"
                    else:
                        new_number += char
                number = new_number
            case "[9]":
                if number[0] == "0":
                    number = "9"
                else:
                    number = number + "9"
            case "[*6]":
                number = int(number) * 6
            case "[bksp]":
                if len(number) <= 1:
                    number = "0"
                else:
                    number = number[:len(number) - 1]
            case "[1->9]":
                new_number = ""
                for char in number:
                    if char == "1":
                        new_number += "9"
                    else:
                        new_number += char
                number = new_number
            case "[oct]":
                number = oct(int(number))[2:]   

        return str(number)

    possible_numbers = set()

    with open("../../inputs/five/input.txt", "r", encoding="utf-8") as file:
        extracted_buttons = ""
        for line in file:
            extracted_buttons = line.split()

        for p in product(extracted_buttons, repeat=3):
            number = "0"
            for operation in p:
                number = press_button(operation, number)

                if number not in possible_numbers:
                    possible_numbers.add(number)

    summation = 0
    for num in possible_numbers:
        summation += int(num)
    print(summation)

def part_two():
    def press_button(button, number):
        old_number = number
        match button:
            case "[/3]":
                number = int(number) // 3
            case "[7]":
                if number[0] == "0":
                    number = "7"
                else:
                    number = number + "7"
            case "[*9]":
                number = int(number) * 9
            case "[0->1]":
                new_number = ""
                for char in number:
                    if char == "0":
                        new_number += "1"
                    else:
                        new_number += char
                number = new_number
            case "[9]":
                if number[0] == "0":
                    number = "9"
                else:
                    number = number + "9"
            case "[*6]":
                number = int(number) * 6
            case "[bksp]":
                if len(number) <= 1:
                    number = "0"
                else:
                    number = number[:len(number) - 1]
            case "[1->9]":
                new_number = ""
                for char in number:
                    if char == "1":
                        new_number += "9"
                    else:
                        new_number += char
                number = new_number
            case "[oct]":
                number = oct(int(number))[2:]   

        if int(number) > 9999:
            return str(old_number)

        return str(number)

    possible_numbers = set()

    with open("../../inputs/five/input.txt", "r", encoding="utf-8") as file:
        extracted_buttons = ""
        for line in file:
            extracted_buttons = line.split()

        # for k in range(1, 10):
        #     for p in product(extracted_buttons, repeat=k):
        #         number = "0"
        #         for operation in p:
        #             number = press_button(operation, number)

        #             if number not in possible_numbers:
        #                 possible_numbers.add(number)

        queue = deque(["0"])
        visited = set()

        while queue:
            current = queue.popleft()

            if current in visited:
                continue

            visited.add(current)

            for button in extracted_buttons:
                new_number = press_button(button, current)
                queue.append(new_number)

        summation = 0
        for num in visited:
            summation += int(num)
        print(summation)

part_one()
part_two()