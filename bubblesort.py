#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'countSwaps' function below.
#
# The function accepts INTEGER_ARRAY a as parameter.
#

def countSwaps(a):
    SwapNum = 0
    Flag = False
    
    while not Flag:
        Flag = True 
        for index in range(len(a) - 1):
            if a[index] > a[index+1]:  
                a[index], a[index+1] = a[index+1], a[index]
                SwapNum += 1
                Flag = False  

    print("Array is sorted in", SwapNum, "swaps.")
    print("First Element:", a[0])
    print("Last Element:", a[-1])


    
    





if __name__ == '__main__':
    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    countSwaps(a)
