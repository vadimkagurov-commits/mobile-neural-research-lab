import math

def sigmoid(z):
    return 1 / (1 + math.exp(-z))


print(sigmoid(-2))
print(sigmoid(0))
print(sigmoid(2))