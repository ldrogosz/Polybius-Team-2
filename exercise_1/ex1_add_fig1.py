import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

# Plotting the point j
plt.scatter(0, 1, color="#1565e6", s=20, zorder=5)
plt.text(0.03, 1.02, "j", fontsize=10, verticalalignment="bottom")

# Plotting the length
plt.plot([0,0],[0,1],color="#46b1f8", ls="-", zorder=4)
plt.text(-0.16, 0.5, r"$|j|=1$", fontsize=8, verticalalignment="center",  color="#000000", rotation=90)

# Adding the angle arc between the x-axis and j
angle_arc = Wedge((0,0),0.4,0,90,color="#6f86ab",fill=False,linewidth=1.5, zorder=2)
angle_arc_bg = Wedge((0,0),0.4,0,90,color="#b7d0fa40",fill=True,linewidth=0,zorder=1)
plt.gca().add_patch(angle_arc)
plt.gca().add_patch(angle_arc_bg)
plt.text(0.03, 0.1, r"$\theta=π/2$", fontsize=8, verticalalignment="center", color="#000000")

# Add axes lines
plt.arrow(-1.5, 0, 3, 0, head_width=0.05, head_length=0.1, length_includes_head=True, color="#000000", zorder=3)
plt.arrow(0, -1.5, 0, 3, head_width=0.05, head_length=0.1, length_includes_head=True, color="#000000", zorder=3)

# Formatting the plot
plt.xlim(-1.5, 1.5)
plt.ylim(-1.5, 1.5)
plt.xlabel("Real axis", fontweight="bold")
plt.ylabel("Imaginary axis", fontweight="bold")
plt.gca().set_aspect("equal")
plt.grid("both", zorder=0)
plt.legend([r"Point j", r"Length $|j|$", r"Angle $\theta$"], loc="lower left")
plt.title(r"Visual representation of $j=e^{j\cdot \frac{\pi}{2}}$", fontweight="bold")
plt.show()
