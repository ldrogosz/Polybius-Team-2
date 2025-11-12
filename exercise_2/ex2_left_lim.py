import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-100,100,1000000)
y = 2+((x+2)**100)*(np.exp((-1)/((x+2)**2)))
y_term1 = (x+2)**100
y_term2 = np.exp((-1)/((x+2)**2))

plt.plot(x,y,color="#1565e6", zorder=3)
plt.plot(x,y_term1,color="#46b1f8", ls="--", zorder=2)
plt.plot(x,y_term2,color="#6f86ab", ls="--", zorder=2)
plt.scatter(-2,2,color="#1565e6", s=20, zorder=2)

plt.xlabel("x-axis", fontweight="bold")
plt.ylabel("y-axis", fontweight="bold")
plt.xlim(-5,1)
plt.ylim(-5,5)
plt.grid("both",zorder=0)
plt.gca().set_aspect("auto", adjustable="box")
plt.legend([r"$y_{left door=}\lim_{x\to{-2}}{2+(x+2)^{100}\cdot e^\frac{-1}{(x+2)^2}}$",r"$\lim_{x\to{-2}}{(x+2)^{100}}$",r"$\lim_{x\to{-2}}{e^{\frac{-1}{(x+2)^2}}}$"],loc="lower left")
plt.title("Limit on left door", fontweight="bold")
plt.show()


