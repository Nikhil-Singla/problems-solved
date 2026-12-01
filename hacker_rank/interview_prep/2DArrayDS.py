#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'hourglassSum' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY arr as parameter.
#

def hourglassSum(arr):
    retval = -100
    for i in range(0, 4):
        for j in range(0, 4):
            top = arr[i][j:j+3]
            middle = arr[i+1][j+1]
            bot = arr[i+2][j:j+3]
            total = sum(top + bot) + middle
            retval = max(total, retval)
            
    return retval

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    arr = []

    for _ in range(6):
        arr.append(list(map(int, input().rstrip().split())))

    result = hourglassSum(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
