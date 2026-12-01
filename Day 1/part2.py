from scripts.utils import *

file = "input.txt"
my_dict = {}

for line in parse_input(file):
    if int(line) in my_dict.keys():
        my_dict[int(line)] =  my_dict[int(line)]+1
    else:
        my_dict.update({int(line): 1})

zmnoz = 1
result = dict(sorted(my_dict.items(), key=lambda x: x[1], reverse=False)[:3])
for st in result.keys():
    zmnoz*=int(st)

print(zmnoz)