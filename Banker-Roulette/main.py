import random
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

# print(friends[random.randint(0, 4)]) : This approach generates a random number
# in the range of the indices

print(random.choice(friends)) # This approach brings a random selection FROM the list
# There's no need for us to remember how many items are in the list