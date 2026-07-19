import math
import json
import os
import matplotlib.pyplot as plt

A = -0.25

if not os.path.exists("results"):
    os.mkdir("results")

x_list = []
y_list = []

x = -10

while x <= 10:
    s1 = 0
    s2 = 0

    for i in range(1, 6):
        s1 = s1 + i * math.cos((i + 1) * x + i)
        s2 = s2 + i * math.cos((i + 1) * A + i)

    y = s1 * s2

    x_list.append(round(x, 2))
    y_list.append(y)

    x = x + 0.1

plt.plot(x_list, y_list)
plt.title("Вариант 15")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.show()

data = []

for i in range(len(x_list)):
    data.append({
        "x": x_list[i],
        "y": y_list[i]
    })

with open("results/result.json", "w", encoding="utf-8") as file:
    json.dump({"data": data}, file, indent=4)