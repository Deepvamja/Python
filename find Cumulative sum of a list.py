
import numpy as np
l = [1, 2, 3, 4]
res = np.cumsum(l)
print(res)



l = [1, 2, 3, 4]
total = 0
res = []
for num in l:
    total += num  
    res.append(total)  
print(res)
