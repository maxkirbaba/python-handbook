import math


import sys


ans = []
for line in sys.stdin:
    ans.append(math.gcd(*list(map(int, line.split()))))

for x in ans:
    print(x)