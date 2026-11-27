import numpy as np

# Arithmetic operations
#========================

arr_1 = np.array([[1,2,3,4],[3,4,5,6]])

arr_2 = np.array([[10,12,13,14],[5,6,7,8]])

print(arr_1 + arr_2)

#[[11 14 16 18]
# [ 8 10 12 14]]

print(arr_1 - arr_2)

# [[ -9 -10 -10 -10]
#  [ -2  -2  -2  -2]]

print(arr_1 * arr_2)

# [[10 24 39 56]
#  [15 24 35 48]]

print(arr_1 / arr_2)

# [[0.1        0.16666667 0.23076923 0.28571429]
#  [0.6        0.66666667 0.71428571 0.75      ]]

print(arr_1 // arr_2)

# [[0 0 0 0]
#  [0 0 0 0]]

# vector calculation
#=====================

arr = np.array([[1,2,3,4],[5,6,7,8]])

print(arr * 2)

# [[ 2  4  6  8]
#  [10 12 14 16]]

print(arr + 2)

print(arr ** 2)


#==================================================

#methods
#=======

a = np.array([[1,2,3,4],[5,6,7,8]])

b = np.array([[3,4,5,6],[2,1,3,4]])

print(np.add(a,b))

print(np.subtract(a,b))

print(np.multiply(a,b))

print(np.divide(a,b))

print(np.sqrt(a))

print(np.square(a))

#=========================================

# vector calculation
#=====================

a = np.array([[1,2,3,4],[5,6,7,8]])

b = np.array([[3,4,5,6],[2,1,3,4]])

print(a + b)

print(a * 2) # vector calculation : all elements in array multiplied with 2 and return in new array

print(a + 2)

print(np.sum(a,axis=None))

print(np.sum(a,axis=0))

print(np.sum(a,axis=1))

#========================================================================

#SORTING
#========

a = np.array([5,4,6,3,7,2])

print(np.sort(a)) # arrange the elements in ascending order

print(np.sort(a)[::-1]) # arrange the elemnets in descending order

#==========================================================================

#SLICING
#=======

array = np.arange(1,21).reshape(5,4)

print(array)

print(array[2:4,1::])

print(array[1:4,1:3])

#============================================================================

#important methods
#=================

a = np.array([20,10,30,25,40])

print(np.argsort(a))         #[1 0 3 2 4]

print(np.argsort(a)[::-1])   #[4 2 3 0 1]

print(np.argmax(a))           #4

print(np.argmin(a))           #1


b = np.array([[3,10,11],[2,5,1],[6,10,4]])

print(np.argmax(b))          #2

print(np.argmax(b,axis=0))   #[2 0 0]

print(np.argmax(b,axis=1))   #[2 1 1]

#=============================================================
#=============================================================

# WHERE
#===========

arr = np.array([10,13,15,20,17])

print(np.where(arr > 15))     #(array([3, 4]),)


b = np.array([[3,10,11],[2,5,1],[6,10,4]])

print(np.where(b > 5))        #(array([0, 0, 2, 2]), array([1, 2, 0, 1]))


print(np.where(b > 5,"pass","fail")) 

# [['fail' 'pass' 'pass']
#  ['fail' 'fail' 'fail']
#  ['pass' 'pass' 'fail']]

# SORTING(two dimensional array)
#==================================

arr = np.array([[30,10,20],[2,5,7],[90,70,80]])

print(arr[:,0:2])

# [[30 10]
#  [ 2  5]
#  [90 70]]

print(arr[0:2,:])

# [[30 10 20]
#  [ 2  5  7]]

print(arr[::-1,:])

# [[90 70 80]
#  [ 2  5  7]
#  [30 10 20]]

print(np.sort(arr)[:,::-1])

# [[30 20 10]
#  [ 7  5  2]
#  [90 80 70]]

print(np.sort(arr)[::-1,:])

# [[70 80 90]
#  [ 2  5  7]
#  [10 20 30]]

print(np.sort(arr)[::-1,::-1])

# [[90 80 70]
#  [ 7  5  2]
#  [30 20 10]]

#=======================================================

arr = np.array([1.67,2.5,3.75,4.65])

print(np.round(arr,decimals=1))

print(np.floor(arr))

print(np.ceil(arr))