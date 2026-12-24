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

# PART 2
"""
Could just rearrange and then count the # of each letter that are
subsequently the same. If there is  change in letter use the positions above 
to find the jump.
"""

# Start at red waypoint.
# Order flips back and forth actually.
# roygbv. You basically need to find the farthest letter relative to the 
# current value.

# ! Precompute greatest distance between waypoints first. 
# ! Then do computation of hops after.

path = "roygbv"
count = { char: 0 for _, char in enumerate(path) }

with open("../../inputs/two/input.txt", "r", encoding="utf-8") as file:
    for line in file:
        for letter in line:
            count[letter] += 1

print(count)

# The key is to start with red, multiply by the number with the length, and then find 
# the next farthest waypoint by iterating left.
# can just hardcode the path that maximizes the number of hops.
best_path = ["r", "v", "b", "g", "y", "o"] 
total_hops = 0

for waypoint in best_path:
    if count[waypoint] > 0:
        if waypoint == "r":
            total_hops += (count[waypoint]) * 6
        else:
            total_hops += (count[waypoint] - 1) * 6

total_hops += 19

print(total_hops)
