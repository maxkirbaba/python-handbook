import math


a = list(map(float, input().split()))
print(math.pow(math.prod(a), 1 / len(a)))
