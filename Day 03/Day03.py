import re

print("starting")

f = open("Day 03/Data.txt")
lines = re.split("\n",f.read())

squares = 0

for i in range(0,len(lines)-1):
    for j in range(0,len(lines[i])):
        if (lines[i][j] == "#"):
            for l in range(i,len(lines)):
                for k in range(j+1,len(lines[i])):
                    if (l + (k-j) >= len(lines) or k - (l-i) < 0 or i+(k-j) >= len(lines) or j-(l-i) < 0):
                        break
                    if (lines[l][k] == "#" and lines[l + (k-j)][k-(l-i)] == "#" and lines[i+(k-j)][j - (l-i)] == "#"):
                        squares += 1
print(squares)

f.close()