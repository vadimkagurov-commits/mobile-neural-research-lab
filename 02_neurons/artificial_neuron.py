
import math

def tanh(z):
    return math.tanh(z)


def relu(z):
    if z > 0:
        return z
    else:
        return 0


def sigmoid(z):
    return 1 / (1 + math.exp(-z))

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

    z = 0

    for i in range(len(inputs)):
        z += inputs[i] * weights[i]

    z += bias

    output = activation(z)

    return output


inputs = [2, 4, 5]
weights = [3, 2, 1]
bias = 2

print(artificial_neuron(inputs, weights, bias, tanh))
print(artificial_neuron(inputs, weights, bias, relu))
print(artificial_neuron(inputs, weights, bias, sigmoid))