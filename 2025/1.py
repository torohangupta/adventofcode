# requires ########################################################################################
###################################################################################################

import time

# clear terminal
print("\033c", end="")

###################################################################################################
###################################################################################################

path = "./input/1.txt"
data = open(path)

# start
start_time = time.time()

# list parsing
data = data.read().split("\n")

###################################################################################################
###################################################################################################

# part 1 processing
result_pt1 = 0

location = 50
for i, v in enumerate(data):
    direction = v[0]
    increment = int(v[1:]) % 100

    if direction is "R":
        location = (location + increment) % 100
    else:
        location = location - increment

        if location < 0:
            location += 100

    if location == 0:
        result_pt1 += 1

# output
print(f"Part 1: {result_pt1}")

###################################################################################################
###################################################################################################

# 7024 too high
# 5723 too low

# part 2 processing
result_pt2 = 0

location = 50
for i, v in enumerate(data):
    direction = v[0]
    increment = int(v[1:])

    # check for overrotates in the positive direction and add them
    # result_pt2 += int(v[1:]) // 100

    if direction is "R":
        new_location = location + increment
        location = new_location % 100
        result_pt2 += new_location // 100

    else:
        new_location = location - increment

        while new_location < 0:
            result_pt2 += 1
            new_location += 100
        location = new_location

        # if location < 0:
        #     location += 100

    if location == 0:
        result_pt2 += 1


# output
print(f"Part 2: {result_pt2}")

###################################################################################################
###################################################################################################

print(f"✔ Finished in {str(round(time.time() - start_time, 5)*1000)} µs")
