## Numpy Exercise
import numpy as np

## Step 1: Create a 4x3 array of all 2s
print("-----------------------------------------------   STEP ONE   -----------------------------------------------")
array1 = np.full((4, 3), 2)
print(array1)
print()

## Step 2: Create a 3x4 array with a range from 0 to 110 where each number increases by 10
print("-----------------------------------------------   STEP TWO   -----------------------------------------------")
array2 = np.arange(0, 111, 10).reshape(3, 4)
print(array2)
print()

## Step 3: Change the layout of the above array to be 4x3, store it in a new array
print("-----------------------------------------------   STEP THREE   -----------------------------------------------")
array3 = array2.reshape(4, 3)
print(array3)
print()

## Step 4: Multiply every elemnt of the above array by 3 and store the new values in a different array
print("-----------------------------------------------   STEP FOUR   -----------------------------------------------")
array4 = array3 * 3
print(array4)
print()

## Step 5: Multiply your array from step one by your array from step 2
print("-----------------------------------------------   STEP FIVE   -----------------------------------------------")
#print(array1 * array2)
#print()
## this worked! why?
## Because array1 is 4x3 and array3 is also 4x3. They have the same shape so they can be multiplied together.

## This errored out... why?
## Because array1 is (4x3) and array2 is (3x4). They have different shapes,
## so NumPy cannot perform element-wise multiplication or broadcasting between them.
print()

## Step 6: Comment out your code from Step 5 and then multiply your array from step 1 by your array from step 3
print("-----------------------------------------------   STEP SIX   -----------------------------------------------")
print(array1 * array3)
## This worked! Why?
## Because array1 and array3 are both 4x3, they have the same shape and can be multiplied together.
print()



