import re

print("starting")

f = open("Day 02/Data.txt")
line = f.read()

waypoints = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}

roygbv = ["r","o","y","g","b","v"]

instructions = {
    "r":0,
    "o":0,
    "y":0,
    "g":0,
    "b":0,
    "v":0
}

for letter in line:
    instructions[letter] += 1

location = 0
distance = 0

for letter in line:
    newLetter = ""
    for i in range(0,len(roygbv)):
        if (instructions[roygbv[(location-i)%6]] > 0):
            instructions[roygbv[(location-i)%6]] -= 1
            newLetter = roygbv[(location-i)%6]
            break
    distance += (waypoints[newLetter] - location)%6
    if (waypoints[newLetter]==location):
        distance += 6
    location = waypoints[newLetter]    


print(distance)

f.close()