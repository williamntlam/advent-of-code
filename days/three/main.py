"""

A square must have equal sidelengths.
We have to scan for all possible squares then.
Smallest square is 2x2. The biggest square is the entire grid input where the
side lengths are equal.
An O(n^2) solution would be to start with a 2x2 square, count all of the possible
squares. Then, you would increase the size of the square by 1 on each size and repeat.

"""

MAX_LINE_LENGTH = 142
forest = []

with open("../../inputs/three/input.txt", "r", encoding="utf-8") as file:
    for line in file:
        forest.append(list(line.strip()))

def check_square(y, x, side_length):
    top_left_check = forest[y][x] == "#"
    top_right_check = forest[y][x + side_length] == "#"
    bottom_left_check = forest[y + side_length][x] == "#"
    bottom_right_check = forest[y + side_length][x + side_length] == "#"

    return top_left_check and top_right_check and bottom_left_check and bottom_right_check

total_squares = 0

for side_length in range(2, MAX_LINE_LENGTH):
    for y in range(MAX_LINE_LENGTH - side_length):
        for x in range(MAX_LINE_LENGTH - side_length):
            if check_square(y, x, side_length - 1):
                total_squares += 1

print(total_squares)
    