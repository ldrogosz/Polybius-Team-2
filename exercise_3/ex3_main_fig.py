import numpy as np
import matplotlib.pyplot as plt

# Setting up the values for the function
x = np.linspace(-100,100,1000000)
x_safe = np.linspace(0,6,1000000)
y = (np.log((x+2)/(x+3)))/(x+3)
y_safe = (np.log((x_safe+2)/(x_safe+3)))/(x_safe+3)

# Plotting the function
plt.plot(x,y,color="#46b1f8", zorder=2)
# Plotting the safe path
plt.plot(x_safe,y_safe,color="#1565e6", zorder=3)

# Plotting the asymptotes
plt.axvline(-2, color="#6f86ab", ls="--",zorder=1)
plt.axvline(-3, color="#6f86ab", ls="--",zorder=1)

#Plotting the entrance and exit points
plt.scatter(0,0, color="#1565e6", s=20, zorder=4)
plt.text(0, 0.02, "Entrance", fontsize=10, verticalalignment="bottom", horizontalalignment="center")
plt.scatter(-6,0, color="#1565e6", s=20, zorder=4)
plt.text(-6, 0.02, "Exit 1", fontsize=10, verticalalignment="bottom", horizontalalignment="center")
plt.scatter(6,0, color="#1565e6", s=20, zorder=4)
plt.text(6, 0.02, "Exit 2", fontsize=10, verticalalignment="bottom", horizontalalignment="center")

# Formatting the plot
plt.xlabel("x-axis", fontweight="bold")
plt.ylabel("y-axis", fontweight="bold")
plt.ylim((-5,1))
plt.xlim(-6.25,6.25)
plt.grid("both",zorder=0)
plt.gca().set_aspect("auto", adjustable="box")
plt.legend([r"$y=\frac{\ln\!\left(\frac{x+2}{x+3}\right)}{x+3}$","Safe Path",r"Asymptotes at $x=-2$ and $x=-3$"], loc="lower right")
plt.title("Room 3 solution", fontweight="bold")
plt.show()