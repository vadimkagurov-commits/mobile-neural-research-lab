def train_neuron(x, y_true, weight, bias, learning_rate, epochs):
    for epoch in range(epochs):

        z = x * weight + bias

        if z > 0:
            prediction = z
        else:
            prediction = 0

        loss = (prediction - y_true) ** 2

        if z > 0:
            relu_derivative = 1
        else:
            relu_derivative = 0

        weight_gradient = (
            2 * (prediction - y_true)
            * relu_derivative * x
        )

        bias_gradient = (
            2 * (prediction - y_true)
            * relu_derivative
        )

        weight = weight - learning_rate * weight_gradient
        bias = bias - learning_rate * bias_gradient

        print(
            "Epoch:", epoch + 1,
            "Prediction:", prediction,
            "Loss:", loss
        )

    return weight, bias
