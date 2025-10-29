import math
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

# Creating a list of positions of Li6 to plot
plot_data = [2] # Initial position
temp = 2
for i in range(2):
    temp *= (math.sqrt(3)+1j)/2 
    plot_data.append(temp)
plot_data.append(2j) # Final position

# Extracting real and imaginary parts for plotting
x = [z.real for z in plot_data]
y = [z.imag for z in plot_data]

# Plotting the positions
plt.scatter(x, y, color="#1565e6", s=20, zorder=4)

# Adding labels to each position
for i, (x_val, y_val) in enumerate(zip(x, y)):
    if i == 0:
        label = r"z$_{initial}$"
    elif i == len(plot_data) - 1:
        label = r"$z_{exit}$"
    else:
        label = r"z$_{}$".format(i)
    plt.text(x_val, y_val, f" {label}", fontsize=12, verticalalignment="bottom")

# Adding vector arrows between positions to show the direction of movement
for i in range(len(plot_data)-1):
    plt.arrow(
        x[i], y[i],
        x[i+1] - x[i], y[i+1] - y[i],
        head_width=0.05, length_includes_head=True, color="#46b1f8", zorder = 3
    )

# Decoratives to show the boundaries of the first room
half_circle = Wedge((0,0),2,0,180,color="#6f86ab",fill=False,linewidth=1.5, zorder=2)
half_circle_bg = Wedge((0,0),2,0,180,color="#b7d0fa40",fill=True,linewidth=0,zorder=0)
plt.gca().add_patch(half_circle)
plt.gca().add_patch(half_circle_bg)
plt.plot([-2,2],[0,0],color="#6f86ab",linewidth=1.5, zorder=2)

# Formatting the plot
plt.xlim(-2.25,2.25)
plt.ylim(-0.75,2.75)
plt.xlabel("Real axis", fontweight="bold")
plt.ylabel("Imaginary axis", fontweight="bold")
plt.gca().set_aspect("equal")
plt.grid("both", zorder = 1)
plt.legend([r"Position after move $z_n$", "Direction of moves"], loc="upper left")
plt.title("Room 1 solution", fontweight="bold")
plt.show()