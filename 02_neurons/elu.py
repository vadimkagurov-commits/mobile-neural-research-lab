import math

def elu(z, alpha=1.0):
    if z > 0:
        return z
    else:
        return alpha * (math.exp(z) - 1)

print(elu(-2))
print(elu(-1))
print(elu(0))
print(elu(2))