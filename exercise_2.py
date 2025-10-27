import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5,5,1000,)

left_door = 2+((x+2)**100)*(np.exp((-1)/((x+2)**2)))
right_door = (np.exp(x+2))/(x+(2*(np.exp(x+2))))

plt.plot(x,left_door,'r-')
plt.plot(x,right_door,'b-') 

plt.scatter(-2,2).set_facecolor('r')

plt.legend([r'$y_{left door=}\lim_{x\to{-2}}{2+(x+2)^{100}\cdot e^\frac{-1}{(x+2)^2}}$',r'$y_{right door}=\lim_{x\to{-2}}{ \frac{e^{x+2}}{x+2e^{(x+2)}}}$'])
plt.title("Solution to exercise 2\nLi6 must choose the left door which will open in 2 minutes\nThe right door will never open",fontweight='bold')
plt.xlabel("x")
plt.ylabel("y")
plt.ylim((-5,5))
plt.xlim(-5,1)
plt.grid('both')
plt.show()