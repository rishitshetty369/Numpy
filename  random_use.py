import numpy as np
#random.default_rng() for random number generator
r=np.random.default_rng()
print(r.integers(1,7))# write integers
# here while printing mention range last number not included
# can also write as
print(r.integers(low=3,high=40))
# can give size how many number we need and in list can also write dimentions
print(r.integers(low=3,high=40,size=(3,2)))# row column
# can set seed as number it keeps the same random result when regenerated
d=np.random.default_rng(seed=1)
print(d.integers(low=3,high=40,size=(3,2)))
