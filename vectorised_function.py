import numpy as np
# vectorised functions
a=np.array([1,2,3])

# sqrt is square root function of numpy np.sqrt(array)
print(np.sqrt(a)) # all elements square root is applied
# round function rounds
b=np.array([1.3,2.5,3.7]) # if 0.5 round down ,if greater than 0.5 round up
# if less than or equal to 0.5 then round down
print(np.round(b))
# floor function always round down
print(np.floor(b))
#celing function round up 
print(np.ceil(b))
# pi is pi value
print(np.pi)