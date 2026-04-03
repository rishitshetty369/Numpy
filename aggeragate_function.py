import numpy as np
# aggegrate function =summarize data and typically return a single value
array1=np.array([[1,2,3,4,5],
                 [6,7,8,9,10]])

print(np.sum(array1))
print(np.mean(array1))
#mean (average) function and sum function
# standard deviation function is std 
print(np.std(array1))
# variation function 
print(np.var(array1))
# minimum and maximum function
print(np.min(array1))
print(np.max(array1))
# position of min or max value is argument function
print(np.argmin(array1))
print(np.argmax(array1))

# we can also specify the axis (axis=0 means all columns operation happens)
# axis =1 means do all rows
print(np.sum(array1,axis=0))
print(np.sum(array1,axis=1))

