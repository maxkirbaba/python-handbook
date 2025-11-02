import math


d_x, d_y = map(int, input().split())
p = list(map(float, input().split()))
p_x = p[0] * math.cos(p[1])
p_y = p[0] * math.sin(p[1])

print(math.dist((d_x, d_y), (p_x, p_y)))
