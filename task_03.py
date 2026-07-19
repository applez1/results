import json
import sys
import matplotlib.pyplot as plt

if len(sys.argv) < 2:
    print("Нужно указать файл!")
    exit()

filename = sys.argv[1]

xlabel = None
ylabel = None

with open(filename, "r", encoding="utf-8") as file:
    data = json.load(file)

x = data["x"]
y = data["y"]

plt.plot(x, y)

plt.xlabel(xlabel)
plt.ylabel(ylabel)

plt.grid(True)

plt.show()