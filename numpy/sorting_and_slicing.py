import numpy as np


#=================================================

# SORTING

#=================================================

#  on 1D
#+++++++++

arr = np.array([1,7,3,4,9,6,5])

print(np.sort(arr))  # in ascending order

print(np.sort(arr)[::-1])   # in descending order

# on 2D
#+++++++

 
print("arr")
arr_7 = np.array([[2,3,5],[7,9,4],[5,2,8]])
print(arr_7)

print("reversing sorted rows")

print(np.sort(arr_7)[::-1,:])

print("reversing sorted column")

print(np.sort(arr_7)[:,::-1])

print("reversing both rows and columns")

print(np.sort(arr_7)[::-1,::-1])


#=================================================
#   SLICING
#==================================================

arr = np.arange(1,21).reshape((4,5))

print(arr)

print(arr[2:4,2::])

print(arr[1:4,1:3])


#================================================================

print("slicing")

print(arr_7[:,0:2])

print(arr_7[0:2,:])

print(arr_7[::-1,:])









