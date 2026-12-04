def relu(z):
    if z > 0:
        return z
    else:
        return 0


def artificial_neuron(x1, x2, w1, w2, b):
    z = x1 * w1 + x2 * w2 + b

    output = relu(z)

    return output


result = artificial_neuron(3, 5, 2, 3, -4)

print(result)
print(artificial_neuron(1, 1, 1, 1, -5))
print(artificial_neuron(2, 2, 2, 2, 0))