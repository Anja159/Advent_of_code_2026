from scripts.utils import *

file = "input.txt"

numbers = {0}

for i in range(3):
    new = set()

    for n in numbers:
        new.add(int(str(n).replace("0", "9")))
        new.add(n // 10)
        new.add(int(str(n).replace("1", "9")))
        new.add(n // 2)
        new.add(int(oct(n)[2:]))
        new.add(n * 10 + 3)
        new.add(n * 10 + 2)
        new.add(n * 9)
        new.add(n * 5)

    numbers.update(new)

print(sum(numbers))