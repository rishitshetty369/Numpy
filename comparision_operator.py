import numpy as np

scores=np.array([91,55,100,73,82,64])
print(scores==100)# retutns boolean for every element
print(scores>=60)
print(scores<60)

# can filter score and reassign

scores[scores<60]=0# condition added in bracket instead of index
print(scores)# here the failing score is made zero 
