import re

print("starting")

f = open("Day 23/Data.txt")
lines = re.split("\n",f.read())

for line in lines:
    print(line)

f.close()