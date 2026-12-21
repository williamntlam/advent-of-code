"""
Path goes like this: roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
Could probably just use roygbv somehow. Something circular perhaps.
The input indicates the next waypoint.
Count the # of single hops that need to be done given the input which
represents the next waypoint.
"""

# ! Assume the robot always starts at a red waypoint.
# ? roygbv - roygbv - roygbv - ...
# If the next hop is a letter before the current sequence, need to add +5
# Otherwise, just find the difference in length between the two 
# (Should be less than 5 since the hops are relatively short)
# Edge case - what if it's v and we want to jump to red? This would be one.
# Maybe some stype of 

# can just compute the distances between each other.
# distances: key -> dictionary(letter: distance)
path = "roygbv"
distances = {}
for index_one in range(len(path)):
    current_letter = path[index_one]
    distances[current_letter] = {}
    for hop in range(len(path)):
        next_letter = path[(index_one + hop) % 6]
        distances[current_letter][next_letter] = hop
    distances[current_letter][current_letter] = 6

# Find a more efficient way of finding the next hop.
# do next_letter_index - current_letter_index if it's negative than add 6.
positions = { char: index for index, char in enumerate(path) }

with open("../../inputs/two/input.txt", "r", encoding="utf-8") as file:
    total_hops = 0
    current_letter = "r"
    for line in file:
        for letter in line:
            if current_letter == letter:
                total_hops += 6
            else:
                distance = positions[letter] - positions[current_letter]
                if distance < 0:
                    distance += 6
                total_hops += distance
            current_letter = letter

print(total_hops)

