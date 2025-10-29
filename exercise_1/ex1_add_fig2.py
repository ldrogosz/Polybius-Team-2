import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

# Plotting the point sqrt(3)+j
plt.scatter(3**(0.5), 1, color="#1565e6", s=20, zorder=5)
plt.text(3**(0.5), 1, r"$\sqrt{3}+j$", fontsize=10, verticalalignment="bottom")

# Plotting the length
plt.plot([0,3**0.5],[0,1],color="#46b1f8", ls="-", zorder=4)
plt.text(0.39, 0.66, r"$|\sqrt{3}+j|=2$", fontsize=8, verticalalignment="center", color="#000000", rotation=30)

# Adding the angle arc between the x-axis and sqrt(3)+j
angle_arc = Wedge((0,0),1,0,30,color="#6f86ab",fill=False,linewidth=1.5, zorder=2)
angle_arc_bg = Wedge((0,0),1,0,30,color="#b7d0fa40",fill=True,linewidth=0,zorder=1)
plt.gca().add_patch(angle_arc)
plt.gca().add_patch(angle_arc_bg)
plt.text(0.31, 0.1, r"$\theta=π/6$", fontsize=8, verticalalignment="center", color="#000000")

# Add axes lines
plt.arrow(-2.5, 0, 5, 0, head_width=0.08, head_length=0.2, length_includes_head=True, color="#000000", zorder=3)
plt.arrow(0, -2.5, 0, 5, head_width=0.08, head_length=0.2, length_includes_head=True, color="#000000", zorder=3)

# Formatting the plot
plt.xlim(-2.5, 2.5)
plt.ylim(-2.5, 2.5)
plt.xlabel("Real axis", fontweight="bold")
plt.ylabel("Imaginary axis", fontweight="bold")
plt.gca().set_aspect("equal")
plt.grid("both", zorder=0)
plt.legend([r"Point $\sqrt{3}+j$", r"Length $|\sqrt{3}+j|$", r"Angle $\theta$"], loc="lower left")
plt.title(r"Visual representation of $\sqrt{3}+j=2\cdot e^{j\cdot \frac{\pi}{6}}$", fontweight="bold")
plt.show()
