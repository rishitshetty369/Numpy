import numpy as np

array=np.array([[1,2,3,4],
                [5,6,7,8],
                [9,10,11,12],
                [13,14,15,16]])
# array[start:end:step]
# like normal slicing very much
print(array[0:4:2])# if nothing written then till end or start just like normal
# if step is negative it start from back and takes steps
# so -1 step reverses the array

print(array[0,0])# selecting element in 2d
print(array[:,0])# gives me all column 0 elements as row not mentioned
# also write : for nothing or error instead of leaving blank
print(array[:,-1])

# for selecting in range 
print(array[:,0:3]) #start:end ,start:end for row and column

print(array[:,::2]) # can also add step ::number is all included and step given