import math

def tanh(z):
    return (math.exp(z) - math.exp(-z)) / (math.exp(z) + math.exp(-z))


print(tanh(-2))
print(tanh(0))
print(tanh(2))