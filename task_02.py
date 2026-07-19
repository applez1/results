import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

def f(x1, x2):
    return (x1**2 + x2**2) / 4000 - np.cos(x1) * np.cos(x2 / np.sqrt(2)) + 1

x1_min = -10
x1_max = 10
x2_min = -10
x2_max = 10

x10 = 0
x20 = 0

step = 0.1

x1 = np.arange(x1_min, x1_max + step, step)
x2 = np.arange(x2_min, x2_max + step, step)

X1, X2 = np.meshgrid(x1, x2)

Y = f(X1, X2)

y0 = f(x10, x20)

plt.figure(figsize=(12, 9))

ax1 = plt.subplot(2, 2, 1, projection="3d")
ax1.plot_surface(X1, X2, Y, cmap=cm.viridis)
ax1.set_title("Изометрический вид")
ax1.set_xlabel("x1")
ax1.set_ylabel("x2")
ax1.set_zlabel("y")
ax1.view_init(30, -60)

ax2 = plt.subplot(2, 2, 2, projection="3d")
ax2.plot_surface(X1, X2, Y, cmap=cm.viridis)
ax2.set_title("Вид сверху")
ax2.set_xlabel("x1")
ax2.set_ylabel("x2")
ax2.set_zlabel("y")
ax2.view_init(90, -90)

ax3 = plt.subplot(2, 2, 3)
y1 = f(x1, x20)
ax3.plot(x1, y1)
ax3.scatter(x10, y0, color="red")
ax3.set_title("y=f(x1)")
ax3.set_xlabel("x1")
ax3.set_ylabel("y")
ax3.grid()

ax4 = plt.subplot(2, 2, 4)
y2 = f(x10, x2)
ax4.plot(x2, y2)
ax4.scatter(x20, y0, color="red")
ax4.set_title("y=f(x2)")
ax4.set_xlabel("x2")
ax4.set_ylabel("y")
ax4.grid()

plt.suptitle("Вариант 6\nТестовая точка (0, 0), f = {:.2f}".format(y0))

plt.tight_layout()
plt.show()