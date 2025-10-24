import math 
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

x = np.linspace(-6,6,1000)
x_1 = np.linspace(0,6,1000)
x_deco = np.linspace(-6,6,1000)

y = (np.log((x+2)/(x+3)))/(x+3)
y_1 = (np.log((x_1+2)/(x_1+3)))/(x_1+3)

plt.plot(x,y,'b--')
plt.plot(x_1,y_1,'r-')
plt.scatter(0,0).set_color('g')
plt.scatter(-6,0).set_color('g')
plt.scatter(6,0).set_color('g')
plt.axhline(0,-6,6).set_color('g')
plt.axvline(-2).set_color('g')
plt.axvline(-3).set_color('g')

plt.xlabel("x")
plt.ylabel("y")
plt.ylim((-2,1))
plt.xlim(-6,6)
plt.grid('both')
plt.show()