import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

# Method 1 using documentation
# random_friend = random.choice(friends)
# print(random_friend)

#print(random.choice(friends))

#Method 2 using variables learnt
# done using length, arrays, random and print

number_of_friends = len(friends) - 1
random_friend = random.randint(1, number_of_friends)
print(friends[random_friend])