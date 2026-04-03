import numpy as np

# print(np.__version__)

# my_list=[1,2,3,4]
# my_list=[my_list]*2 # regular python multiply will make this list twice
# print(my_list)

array=np.array([1,2,3,4])
print(array)
print(type(array))
array=array*2. # when it is a numpy array and multiply is used it multiplies each element of the array
print(array)
