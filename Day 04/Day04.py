import re

print("starting")

f = open("Day 04/Data.txt")
line = re.sub("\n","",f.read())

print(line)

sum = 0



for i in range(0,len(line)):
    testString = line[0:i+1]
    works = True
    for j in range(i,len(line)):
        if (testString[j%(i+1)]=="?"):
            testString = testString[:j%(i+1)] + line[j] + testString[j%(i+1)+1:]
        if (line[j] !="?" and testString[j%(i+1)] != line[j]):
            works = False
            break
    if (works):
        sum += i+1
        break

print(sum)

f.close()