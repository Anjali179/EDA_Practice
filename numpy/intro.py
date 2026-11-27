import numpy as np

arr = np.array([1,2,3,4])

print(arr)   #[1 2 3 4]

#ndim
#==================

print(arr.ndim) 

arr_2 = np.array([[1,2,3,4],[5,6,7,8]])

print(arr_2)

print(arr_2.ndim)

arr_3 = np.array([[[1,2,3,4],[5,6,7,8]],
                 [[1,2,3,4],[5,6,7,8]],
                 [[1,2,3,4],[5,6,7,8]]])

print(arr_3)

print(arr_3.ndim)

#shape
#=====================

print(arr.shape)

print(arr_2.shape)

print(arr_3.shape)

#(4,)
# (2, 4)
# (3, 2, 4)

#zero matrix
#================

matrix = np.zeros((3,4),dtype=int)

print(matrix)

#one matrix
#==============

matrix_1 = np.ones((3,4),dtype=int)

print(matrix_1)

#full matrix
#================

matrix_2 = np.full(shape=(3,4),fill_value=4,dtype=int)

print(matrix_2)

#identity matrix
#===============

matrix_3 = np.identity(n=3,dtype=int)
print(matrix_3)

print(np.eye(N=3,dtype=int))

#reshape
#=============

arr = np.array([1,2,3,4,5,6,7,8])

print(arr.reshape(2,4))

print(arr.reshape(4,2))

arr_1 = np.array([i for i in range(1,9)])

print(arr_1)

arr_3 = np.arange(1,8)

print(arr_3)

#=================================================

print(np.arange(1,9).reshape(2,4).ndim)

#flatten
#================

arr_5 = np.arange(1,9).reshape(2,4)

print(arr_5)

print(arr_5.flatten())