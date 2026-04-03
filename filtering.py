import numpy as np
# filtering refers to the process of selecting elements
#from an array that match the given conditions
ages=np.array([[21,17,19,20,16,30,18,65],
              [39,22,15,99,18,19,10,21]])

teenagers=ages[ages<18]
print(teenagers)
adults=ages[(ages<=18) & (ages<65)]# here & instead of and like c for numpy
print(adults)
# here or is | like in c same i numpy
seniors=ages[ages>=65]
print(seniors)
evens=ages[ages%2==0]
print(evens)
odds=ages[ages%2!=0]
print(odds)
# here original shape changes and one list is otput
# use where function to preserve the orignal shape of array

adult=np.where(ages>=18,ages,0)
# follows format np.where(condition,array name,what to put in place of rejected values)

print(adult)