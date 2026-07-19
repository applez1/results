import json
import sys
import matplotlib.pyplot as plt

if len(sys.argv) < 2:
    print("Нужно указать файл!")
    exit()

filename = sys.argv[1]

xlabel = None
ylabel = None

for arg in sys.argv[2:]:
    if arg.startswith("--xlabel="):
        xlabel = arg.split("=")[1]
    elif arg.startswith("--ylabel="):
        ylabel = arg.split("=")[1]

with open(filename, "r", encoding="utf-8") as file:
    data = json.load(file)

x = data["x"]
y = data["y"]

plt.plot(x, y)

plt.xlabel(xlabel)
plt.ylabel(ylabel)

plt.grid(True)

plt.show()