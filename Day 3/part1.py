from scripts.utils import *

file = "input.txt"
a = parse_grid(file)

kvadratki = 0

for i in range(len(a)):
    for j in range(len(a[i])):
        for dolzine in range (1, min(len(a)-i, len(a[i])-j)):
            if a[i][j] == '#' and a[i+dolzine][j+dolzine] == '#' and a[i][j+dolzine] == "#" and a[i+dolzine][j] == '#':
                kvadratki += 1

print(kvadratki)