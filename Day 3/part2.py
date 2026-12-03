from scripts.utils import *

file = "input.txt"
a = parse_grid(file)

kvadratki = 0

for i in range(len(a)):
    for j in range(len(a[i])):
        for dolzine in range(1, min(len(a)-i, len(a[i])-j)):
            for zamik in range(0, min(j, len(a)-i-dolzine-1)+1):
                if a[i][j] == '#' and a[i+zamik][j+dolzine] == '#' and a[i+dolzine][j-zamik] == '#' and a[i+dolzine+zamik][j+dolzine-zamik] == '#':
                    kvadratki += 1

print(kvadratki)