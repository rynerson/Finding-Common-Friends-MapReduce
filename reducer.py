#!/usr/bin/env python3
import sys
def intersection(fl1, fl2):
    #Sets don't allow duplicate values
    result = list(set(fl1).intersection(set(fl2)))
    return result
def emit(outputKey, outputValue):
    print(f'{outputKey}\t{outputValue}')

lines = (line.strip() for line in sys.stdin)

for line1, line2 in zip(lines, lines):
    #Get the two friend lists
    outputKey, FriendList1 = line1.strip().split('\t')
    outputKey, FriendList2 = line2.strip().split('\t')
    #Convert the lists to a list of numbers
    fl1 = [int(num1) for num1 in FriendList1.split()]
    fl2 = [int(num2) for num2 in FriendList2.split()]

    outputValue = intersection(fl1, fl2)
    #Sort in ascending order
    outputValue.sort()
    #Print the result
    emit(outputKey, outputValue)



