reset = 0
enable = 1
input_a = 1
input_b = 1
output = (1 - reset) * enable * input_a * input_b
print("Calculated output:", output)
