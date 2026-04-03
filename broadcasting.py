import numpy as np
#broadcasting allows numpy to perform operations on arrays
#with different shapes by virtually expanding dimentions
# so they match the larger arrays shape

# broadcasting can be done when
# both have same dimention or one of the dimentions is one(1)

array1=np.array([[1,2,3,4]])
array2=np.array([[1],[2],[3],[4]])
print(array1.shape)
print(array2.shape)
# read dimentions from left to right
print(array1*array2)
# needs equal elements or single list in row or column(1) to work
#array1=np.array([1,2,3,4],[5,6,7,8]). then it is error if we broadcast and do multiplication with array2
array3=np.array([1,2,3,4,5,6,7,8,9,10])
array4=np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
print(array3.shape)
print(array4.shape)

print(array3*array4)

