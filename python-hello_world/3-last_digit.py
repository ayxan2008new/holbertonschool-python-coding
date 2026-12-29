#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
# YOUR CODE HERE
l = abs(number) % 10 * ((-1) ** (number < 0))
print("Last digit of", number, "is", l, end="")
if l > 5:
    print(" and is greater than 5")
elif l == 0:
    print(" and is 0")
else:
    print(" and is less than 6 and not 0")
