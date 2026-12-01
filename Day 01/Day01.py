import re

print("starting")

f = open("Day 01/Data.txt")

ids = {}

lines = re.split("\n",f.read())

for line in lines:
    if (line not in ids):
        ids[line] = 1
    else:
        ids[line] += 1

first = [100000,0]
second = [10000,0]
third = [1000000,0]

for id in ids:
    if (ids[id]<first[0]):
        third = second.copy()
        second = first.copy()
        first[0] = ids[id]
        first[1] = id
    elif (ids[id]<second[0]):
        third = second.copy()
        second[0] = ids[id]
        second[1] = id
    elif (ids[id]<third[0]):
        third[0] = ids[id]
        third[1] = id

print(first[1],second[1],third[1])
print(int(first[1])*int(second[1])*int(third[1]))

f.close()