import math

def gelu(x):
    return 0.5 * x * (1 + math.tanh(
        math.sqrt(2 / math.pi) * (x + 0.044715 * x**3)
    ))

print(gelu(-2))
print(gelu(-1))
print(gelu(0))
print(gelu(1))
print(gelu(2))