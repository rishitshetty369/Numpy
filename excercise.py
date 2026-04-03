import numpy as np

radii=np.array([1,2,3])
# to ger area of each circle(element)
print(np.pi*radii**2)# works on each element

array1=np.array([1,2,3])
array2=np.array([4,5,6])
print(array1+array2)# individual element is added here
print(array1-array2)# always works on individual element

print(array1*array2)
print(array1/array2)
print(array1**array2)
