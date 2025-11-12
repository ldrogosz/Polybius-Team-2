import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

x, y = sp.symbols("x y")
limit = sp.limit((1-x)/(x**5),x,0)
print(f"The limit y = (1-x)/(x**5)+1 as x→0 is: {limit}")

x_1 = np.linspace(-100,-1e-10,1000000)
x_2 = np.linspace(1e-10,100,1000000)
y_1=(1-x_1)/(x_1**5)
y_2=(1-x_2)/(x_2**5)

plt.plot(x_1,y_1,color="#1565e6")
plt.axvline(0,color="#6f86ab", ls="--")
plt.plot(x_2,y_2,color="#1565e6")
plt.ylim(-2,2)
plt.xlim(-10,10)
plt.xlabel("x-axis", fontweight="bold")
plt.ylabel("y-axis", fontweight="bold")
plt.grid("both")
plt.legend([r"$y=\frac{1-x}{x^5}$",r"Asymptote $x=0$"], loc="lower right")
plt.title(r"Limit $\lim_{x\rightarrow0}{\frac{1-x}{x^5}}$", fontweight="bold")
plt.gca().set_aspect("auto", adjustable="box")
plt.show()