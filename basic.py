#default vslue always float in numpy array



import numpy as np 

a =np.arange(1,5)#print range from 1 to 5 
print(a)


b=np.array([[1,2],[3,4]]) #2d array
print(b)
c=np.array([[[1,2,3],[3,4,5],[5,6,9 ]]],dtype=float)#3d array

print(c)

d = np.arange(1,11).reshape(5,2)#can convert 1d array into multi dimensional array 
print(d)

e=np.ones((3,3))#all elements with 1 value and 3,4 is dimensions and np.zeros for zero
print(e)

f=np.random.random((3,4))#random no between o and 1
print(f)

g=np.linspace(-10,10,10)#lower range then higher range then total no between that range with same difference
print(g)

h=np.identity(3)
print(h)

