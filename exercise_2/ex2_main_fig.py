import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5,5,1000,)

left_door = 2+((x+2)**100)*(np.exp((-1)/((x+2)**2)))
right_door = (np.exp(x+2))/(x+(2*(np.exp(x+2))))

# Limit parts to check behavior near x = -2
y_ld_prt = (x+2)**100
y_ld_e = np.exp((-1)/((x+2)**2))

plt.plot(x,left_door,'r-')
plt.plot(x,right_door,'b-')
plt.plot(x,y_ld_e,'g--')
plt.plot(x,y_ld_prt,'m--')

plt.scatter(-2,2).set_facecolor('r')

plt.legend([r'$y_{left door=}\lim_{x\to{-2}}{2+(x+2)^{100}\cdot e^\frac{-1}{(x+2)^2}}$',r'$y_{right door}=\lim_{x\to{-2}}{ \frac{e^{x+2}}{x+2e^{(x+2)}}}$'])
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.xlim(-5,1)
plt.ylim(-5,5)
plt.grid('both')
plt.show()