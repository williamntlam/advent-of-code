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
    
"""

Part II

Do the simple brute force solution first.
Just count all possible squares that could fit in the 2D array

I don't know if this works due to the many orientations the rotated square
could have.

Maybe I can use the inverse? A square is able to be rotated if the inverse
points are there. I actually think that's the solution.
Think about the process of rotating, there's a pattern in how
you get all the corners and it is repeatable.
So for each pair of points, try to find the inverse / rotations of each point
and see if all possible points are present there.

I could also simplify. Take a box. Rotate it and for each rotation check
if there's a normal square. There would be 8 rotations to check then.

Matching diagonals? Parallel Lines? What's the best way to look at it?
How about I pair up all points and find the slope. From there, I check if the points 
are present if it was flipped.

Almost like taking the inverse or mirror in a way.

I don't think the inverse works. A simple counterexample would be if you took the x
and y intercepts and tried to flip them. It doesn't create a rectangle.

I think x and y intercepts being equal works.

How about I find the side length between two points, and then add it perpendicular to see if 
the other points exist.

"""

# Store all valid points in a set.
points = set()

for y in range(len(forest)):
    for x in range(len(forest[y])):
        if forest[y][x] == "#":
            points.add((y, x))

total_squares = 0

for A in points:
    y2, x2 = A

    for B in points:
        y1, x1 = B

        # B must come after A.
        if B <= A:
            continue

        # Calculate displacement from A to B.
        dy = y1 - y2
        dx = x1 - x2

        # Rotate displacement by 90 degrees.
        perpendicular_dx = -dy
        perpendicular_dy = dx

        # Calculate the remaining two corners.
        C = (y2 + perpendicular_dy, x2 + perpendicular_dx)
        D = (y1 + perpendicular_dy, x1 + perpendicular_dx)

        # Check if the remaining corners exist.
        if C not in points or D not in points:
            continue

        # Ensure A is the topmost-leftmost corner.
        if A != min(A, B, C, D):
            continue

        total_squares += 1

print(total_squares)