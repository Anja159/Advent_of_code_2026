from utils import *

file = "input.txt"
tot = 0

for koda in parse_input(file):

    for n in range(1, len(koda) + 1):
        vzorec = ["?"] * n
        ok = True

        for i in range(len(koda)):
            if koda[i] == "?":
                continue

            if vzorec[i % n] == "?":
                vzorec[i % n] = koda[i]
            elif vzorec[i % n] != koda[i]:
                ok = False
                break

        if ok:
            tot += n
            break

print(tot)
