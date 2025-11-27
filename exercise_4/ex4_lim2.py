import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

x, y = sp.symbols("x y")
limit = sp.limit(((x)/(x-1))+1,x,1)
print(f"The limit y = x/(x-1)+1 as x→1 is: {limit}")

x_1 = np.linspace(-100,1-1e-10,1000000)
x_2 = np.linspace(1+1e-10,100,1000000)
y_1=((x_1)/(x_1-1))+1
y_2=((x_2)/(x_2-1))+1

plt.plot(x_1,y_1,color="#1565e6")
plt.axvline(1,color="#6f86ab", ls="--")
plt.plot(x_2,y_2,color="#1565e6")
plt.ylim(-1,5)
plt.xlim(-9,11)
plt.xlabel("x-axis", fontweight="bold")
plt.ylabel("y-axis", fontweight="bold")
plt.grid("both")
plt.legend([r"$y=\frac{x}{x-1}+1$",r"Asymptote $x=1$"], loc="lower right")
plt.title(r"Limit $\lim_{x\rightarrow1}{\frac{x}{x-1}+1}$", fontweight="bold")
plt.gca().set_aspect("auto", adjustable="box")
plt.show()