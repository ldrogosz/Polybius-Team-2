import math 
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

x = np.linspace(1,-2,1000)
x_1 = np.linspace(-5,-2,10000)

left_door = 2+((x+2)**100)*((-1)/np.exp((x+2)**2)) # This one is 2
right_door = (np.exp(x+2))/(x+(2*(np.exp(x+2)))) # From WLFRM - this one DNE

left_door1 = 2+((x_1+2)**100)*((-1)/np.exp((x_1+2)**2)) # This one is 2
right_door1 = (np.exp(x_1+2))/(x_1+(2*(np.exp(x_1+2)))) # From WLFRM - this one DNE

plt.plot(x,left_door,'r-')
plt.plot(x,right_door,'b-') 
plt.plot(x_1,left_door1,'r-')
plt.plot(x_1,right_door1,'b-')

plt.scatter(-2,2).set_facecolor('r')
plt.axvline(-2).set_linestyle('--')

plt.legend([r'$y_{left door=}\lim_{x\to{-2}}{2+(x+2)^{100}\cdot\frac{-1}{e^{(x+2)^2}}}$',r'$y_{right door}=\lim_{x\to{-2}}{ \frac{e^{x+2}}{x+2e^{(x+2)}}}$'])
plt.suptitle("Exercise 2 solution",fontweight='bold')
plt.title("Li6 must choose the left door which will open in 2 minutes\nThe right door will never open",fontweight='bold')
plt.xlabel("x")
plt.ylabel("y")
plt.ylim((-3,3))
plt.xlim(-5,1)
plt.grid('both')
plt.show()