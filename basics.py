#importing numpy and doing basic operations
import numpy as np
from numpy import dtype

a=np.array([1,2,4,5,6])
print(a)
a=np.array(42)
print(a)
print(f"zeros ",np.zeros([5,4]))
print(np.ones([1,5],dtype=int))
print(np.full([2,3],2))
#gives random values based on the data type and limit
print(f"empty",np.empty(2,int))
# starting from 1 to 10 with 5 equal part of numbers
# between start and end
print(np.linspace(1,10,5))
print(np.logspace(1,3,2))
print(np.random.rand(3,4))
print(np.random.randint(1,10,[2,3]))