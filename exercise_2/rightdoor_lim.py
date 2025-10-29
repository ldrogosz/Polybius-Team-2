import numpy as np
import matplotlib.pyplot as plt

x_left = np.linspace(-100,-2-1e-10,1000000)
y_left = (np.exp(x_left+2))/(x_left+(2*(np.exp(x_left+2))))

x_right = np.linspace(-2+1e-10,100,1000000)
y_right = (np.exp(x_right+2))/(x_right+(2*(np.exp(x_right+2))))

plt.plot(x_left,y_left,color="#1565e6", zorder=3)
plt.plot(x_right,y_right,color="#1565e6", zorder=3)

plt.axvline(-2,color="#6f86ab", ls="--", zorder=1)

plt.xlabel("x-axis", fontweight="bold")
plt.ylabel("y-axis", fontweight="bold")
plt.xlim(-5,1)
plt.ylim(-5,5)
plt.grid("both",zorder=0)
plt.gca().set_aspect("auto", adjustable="box")
plt.legend([r"$y_{right door}=\lim_{x\to{-2}}{ \frac{e^{x+2}}{x+2e^{(x+2)}}}$"],loc="lower right")
plt.title("Limit on right door", fontweight="bold")
plt.show()
