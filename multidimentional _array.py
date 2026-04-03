import numpy as np

a=np.array('A') # 0 dimention array. point
print(a.ndim)# ndim is for checking the dimentions of array 

a=np.array(['a','b','c,'])# this is 1 dimentional row
print(a.ndim)

a=np.array([['a','b','c'],  # is two dimentional array row and column
            ['e','f','g'],
            ['h','i','j']]) #even writing it on one line is same
print(a.ndim)

a=np.array([[['a','b','c'],['e','f','g'],['h','i','j']],# three dimentional
           [['a','b','c'],['e','f','g'],['h','i','j']], # needs consistent elements in list
           #means that equal no. of elements in all list
           [['a','b','c'],['e','f','g'],['h','i','j']]]) # if one list has less or more element error
print(a.ndim)# 3d array means that list me list(multiple) aise list ka list(multiple)
print(a.shape)# gives tuple of layers of list
# each row has three layers

a=np.array([[['a','b','c'],['e','f','g'],['h','i','j']],# three dimentional
           [['a','b','c'],['e','f','g'],['h','i','j']], ])
print(a.shape)#. no. of row  noof column on of element in each list

print (a[0,0,1])# accessing specific element row column no in list 
# starts with 0. if giving only one then entire row is selected

b=np.array([[['a','b','c'],['D','e','f',],['G','h','i']],# ALPHABETS
           [['J','k','L'],['M','N','O'],['P','Q','R']],
           [['S','T','U'],['V','W','X'],['Y','Z','_']]])

word=b[0,0,0]+b[1,2,0]+b[1,2,0]+b[1,0,2]+b[0,1,1]
print(word)# used array index to make word

