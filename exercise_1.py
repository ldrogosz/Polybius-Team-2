import cmath
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

half_circle = Wedge((0,0),2,0,180,width=0.01,color='grey',fill=False)
plt.gca().add_patch(half_circle)
plt.axhline(0,-2,2,color='grey')

plt.xlabel("Real")
plt.ylabel("Imaginary")
plt.grid('both')

alpha = 2
u = (cmath.sqrt(3)+1j)/2
z_initial = ((-2)**alpha)*(1j**(4*alpha))*(abs((cmath.sqrt(3)+1j)/((cmath.sqrt(3)-1j)**alpha)))
z_exit = 2j
k=(cmath.log(2j)-cmath.log(z_initial))/(cmath.log(u))

plot_data = [z_initial]

temp = z_initial
for i in range(int(round(k.real))-1):
    temp *=u
    plot_data.append(temp)

plot_data.append(z_exit)

x = [z.real for z in plot_data]
y = [z.imag for z in plot_data]

plt.scatter(x, y, color='#0398fc', zorder=3)

for i, (x_val, y_val) in enumerate(zip(x, y)):
    if i == 0:
        label = r"z$_{initial}$"
    elif i == len(plot_data) - 1:
        label = r"$z_{exit}$"
    else:
        label = r"z$_{}$".format(i)
    plt.text(x_val, y_val, f" {label}", fontsize=12, verticalalignment='bottom')

for i in range(len(plot_data)-1):
    plt.arrow(
        x[i], y[i],
        x[i+1] - x[i], y[i+1] - y[i],
        head_width=0.04, length_includes_head=True, color='#70c6ff'
    )

plt.suptitle("Exercise 1 solution",fontweight='bold')
plt.title(f"Li6 needs {round(k.real)} moves to exit the first room", fontweight='bold')
plt.show()