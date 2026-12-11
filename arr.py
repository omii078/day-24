import numpy as np
num1 = np.array([[10, 20, 30, 40, 50]])
num2 = np.array_split(num1, 3)
num3 = np.where(num1 >= 20)
print(num3)

import numpy as np
num11 = np.array([[20,10,40,30,50,]])
num12 = np.sort(num11)
print(num12)