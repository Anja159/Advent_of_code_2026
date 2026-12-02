from utils import *

# Whole input
file = "input.txt"
a = whole_input(file)


pot = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

tot = 0
trenutna = "r"

for ukaz in a:
    if ukaz == trenutna:
        tot += 6
    else:
        if pot.get(trenutna) > pot.get(ukaz):
            tot += 6 - abs(pot[ukaz] - pot[trenutna])
        else: 
            tot += abs(pot[ukaz] - pot[trenutna])
        trenutna = ukaz
