def relu(z):
    if z > 0:
        return z
    else:
        return 0


print(relu(-15))
print(relu(7))
print(relu(0))