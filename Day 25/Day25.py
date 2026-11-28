import re

print("starting")

f = open("Day 25/Data.txt")
lines = re.split("\n",f.read())

for line in lines:
    print(line)

f.close()