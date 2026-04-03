import numpy as np
# np.random.seed(seed=1)# can call seed function
print(np.random.uniform())# gives random float num between 0 and 1
print(np.random.uniform(low=-1,high=1,size=(3,2)))

# shffule array function
a=np.random.default_rng()# a is having the random number genarator
array=np.array([1,2,3,4,5])
a.shuffle(array)
print(array)
# choice function
fruits=np.array(['apple','orange','banana','grapes'])
fruit=a.choice(fruits,size=(3,3))
print(fruit)

