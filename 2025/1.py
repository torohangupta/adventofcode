# requires ######################
import time

print("\033c", end="")


# print(782//99)
# print(782/99)
# print(782%99)
# print(8%99)
# print(.898989898989899*99)

path = "./input/1.txt"
data = open(path)

# start
start_time = time.time()

# list parsing
data = data.read().split("\n")


# part 1 processing
result_pt1 = 0

location = 50
for i, v in enumerate(data):
    # print(i, v)
    direction = v[0]
    dial = int(v[1:]) % 100

    if direction is "R":
        if location + dial > 99:
            location = location + dial - 99
        else:
            location += dial

    else:
        # 5, -7 -> 94 == 99+5 = 104 -7 = 97
        if location - dial < 0:
            location = 99 + location - dial
        else:
            location -= dial

    # print(location)
    if location == 0:
        result_pt1 += 1

# output
print(f"Part 1: {result_pt1}")


# part 2 processing
result_pt2 = 0

# output
print(f"Part 2: {result_pt2}")

print(f"✔ Finished in {str(round(time.time() - start_time, 5)*1000)} µs")
