def leaky_relu(z, alpha=0.01):
    if z > 0:
        return z
    else:
        return alpha * z

print(leaky_relu(-10))
print(leaky_relu(-5))
print(leaky_relu(0))
print(leaky_relu(5))