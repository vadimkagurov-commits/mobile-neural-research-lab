import math

def softmax(values):
    exp_values = []

    for value in values:
        exp_values.append(math.exp(value))

    total = sum(exp_values)

    probabilities = []

    for value in exp_values:
        probabilities.append(value / total)

    return probabilities


result = softmax([1, 2, 3])

print(result)
print(sum(result))