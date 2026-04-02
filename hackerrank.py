#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'reverseArray' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY a as parameter.
#

def reverseArray(a):
    # Write your code here
    # two pointer solution 
    # loop through the array 
    start = 0
    end = len(arr) - 1
    for item in a:
        if start >= end:
            return a
        current_start = a[start]
        a[start] = a[end]
        a[end] = current_start
        # update the pointers
        start += 1
        end -= 1
        
    # 0 , 3, [2, 4, 3, 1], 1, 2, [2, 3, 4, 1] , 2, 1
    # time complexity o(log(n)) and space complexity o(n)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    arr_count = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    res = reverseArray(arr)

    fptr.write(' '.join(map(str, res)))
    fptr.write('\n')

    fptr.close()
