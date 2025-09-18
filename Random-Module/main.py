import random

if random.randint(0, 1) == 0:
    print("Tails")
else:
    print("Heads")

# To generate a random INTEGER number we can use the function:
# random.randint(a, b) where a and b is the range - a, b inclusive

# To generate a random floating point number between 0.0 and 1.0 we use:
# random.random() - 0 and 1 inclusive

# To generate a random floating number between a range of a and b we use:
# random.uniform(a, b) - a and b is inclusive