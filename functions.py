#only imp one

import numpy as np

a=np.random.random((3,4))
a=np.round(a*100)
print(a)
print(np.max(a))#metrix ka max
print(np.max(a,axis=1))#raw ka max and 0 for column
