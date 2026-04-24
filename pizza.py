# small = 6
# medium = 8
# large = 12

import math
n = int(input())
sizeDict = {}
for i in range(n):
    boxSize, numOfPizza = input().split()
    numOfPizza = int(numOfPizza) # convert to integer because it is a string due to input() = string
    boxSize = boxSize.upper()
    if boxSize in sizeDict:
        # add numOfPizza to curr val
        sizeDict[boxSize] += numOfPizza
    else:
        # add boxSize with value
        sizeDict[boxSize] = numOfPizza

sVal = 0
mVal = 0
lVal = 0

for item in sizeDict:
    if item == "S":
        sVal += math.ceil(sizeDict[item]/6)
    elif item == "M":
        mVal += math.ceil(sizeDict[item]/8)
    else:
        lVal += math.ceil(sizeDict[item]/12)

print(sVal + mVal + lVal)
