def relu(z):
    if z > 0:
        return z
    else:
        return 0

def artificial_neuron(inputs, weights, bias, activation):

    if len(inputs) == 0:
        raise ValueError("Inputs must not be empty")

    if len(inputs) != len(weights):
        raise ValueError("Inputs and weights must have the same length")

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

def neuron_layer(inputs, weights, biases, activation):

    if len(weights) != len(biases):
        raise ValueError("Weights and biases must have the same length")

    outputs = []

    for i in range(len(weights)):

        output = artificial_neuron(
            inputs,
            weights[i],
            biases[i],
            activation
        )

        outputs.append(output)

    return outputs

def forward_propagation(inputs, layers):

    current_inputs = inputs

    for layer in layers:

        current_inputs = neuron_layer(
            current_inputs,
            layer["weights"],
            layer["biases"],
            layer["activation"]
        )

    return current_inputs

layers = [

    {
        "weights": [
            [2, 3],
            [1, 2],
            [3, 1]
        ],
        "biases": [1, 0, 2],
        "activation": relu
    },

    {
        "weights": [
            [1, 2, 1],
            [2, 1, 3]
        ],
        "biases": [1, 2],
        "activation": relu
    },

    {
    "weights": [
        [1, 1]
    ],
    "biases": [3],
    "activation": relu
}

]

inputs = [2, 4]

result = forward_propagation(inputs, layers)

print("Network output:", result)