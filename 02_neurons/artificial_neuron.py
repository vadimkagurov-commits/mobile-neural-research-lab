import math

def relu(z):
    if z > 0:
        return z
    else:
        return 0


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


def tanh(z):
    return math.tanh(z)


def leaky_relu(z, alpha=0.01):
    if z > 0:
        return z
    else:
        return alpha * z


def elu(z, alpha=1.0):
    if z > 0:
        return z
    else:
        return alpha * (math.exp(z) - 1)


def gelu(z):
    return 0.5 * z * (1 + math.tanh(
        math.sqrt(2 / math.pi) * (z + 0.044715 * z**3)
    ))


def artificial_neuron(inputs, weights, bias, activation):

    if len(inputs) == 0:
        raise ValueError("Inputs must not be empty")

    if len(inputs) != len(weights):
        raise ValueError(
            "Inputs and weights must have the same length"
        )

    for value in inputs:
        if not isinstance(value, (int, float)):
            raise TypeError("All inputs must be numbers")

    for weight in weights:
        if not isinstance(weight, (int, float)):
            raise TypeError("All weights must be numbers")

    if not isinstance(bias, (int, float)):
        raise TypeError("Bias must be a number")

    if not callable(activation):
        raise TypeError("Activation must be a function")

    z = 0

    for i in range(len(inputs)):
        z += inputs[i] * weights[i]

    z += bias

    output = activation(z)

    if not isinstance(output, (int, float)):
        raise TypeError("Activation must return a number")

    return output

inputs = [2, 4, 5]
weights = [3, 2, 1]
bias = 2

print("ReLU:", artificial_neuron(inputs, weights, bias, relu))
print("Sigmoid:", artificial_neuron(inputs, weights, bias, sigmoid))
print("Tanh:", artificial_neuron(inputs, weights, bias, tanh))
print("Leaky ReLU:", artificial_neuron(inputs, weights, bias, leaky_relu))
print("ELU:", artificial_neuron(inputs, weights, bias, elu))
print("GELU:", artificial_neuron(inputs, weights, bias, gelu))
