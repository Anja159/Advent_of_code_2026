from utils import *

file = "input.txt"
a = whole_input(file)

dict = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
tabela = [0]*6

tot = 0
trenutna = 0

for ukaz in a:
    tabela[dict[ukaz]] += 1

for i in range(len(a)):
    for kandidat in range(6):
        index = (trenutna - kandidat) % 6
        if tabela[index] > 0:
            tot += 6 - kandidat
            tabela[index] -= 1
            trenutna = index
            break

print(tot)
