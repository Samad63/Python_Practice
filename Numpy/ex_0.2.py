''' Attributes of Numpy Array 
    1. ndim = give dimensions
    2. shape = give shape
    3. size = give no of elements
    4. dtype = give data type
    5. itemsize = give size of elements

'''
import numpy as np
list1 = [10, 20, 30, 40, 50]
array1 = np.array(list1)
print(array1)
print(array1.ndim)
print(array1.size)
print(array1.shape)
print(array1.dtype)
print(array1.itemsize)



import numpy as np
list2 = [10, 20 ,30], [40, 50, 60], [70, 80, 90]
array2 = np.array(list2)
print(array2)
print(array2.size)
print(array2.ndim)
print(array2.shape)
print(array2.dtype)
print(array2.itemsize)



