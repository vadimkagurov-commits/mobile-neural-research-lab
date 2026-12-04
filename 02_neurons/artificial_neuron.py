def relu(z):
    if z > 0:
        return z
    else:
        return 0


def artificial_neuron(inputs, weights, bias):
    z = 0

    for i in range(len(inputs)):
        z += inputs[i] * weights[i]

    z += bias

    output = relu(z)

    return output


inputs = [2, 4, 5]
weights = [3, 2, 1]
bias = 2

result = artificial_neuron(inputs, weights, bias)

print(result)