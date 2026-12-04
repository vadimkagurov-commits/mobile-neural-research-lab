def step_function(z):
    if z >= 0:
        return 1
    else:
        return 0


print(step_function(8))
print(step_function(-4))
print(step_function(0))