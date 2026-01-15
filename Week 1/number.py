# import the random library so we can use its functions
import random

# generate a random number between 1 and 10
num = random.randint(1, 999999)

# any number divisable by 2 is evem and will have a remainder of 0
# any number not divisible by 2 is odd and will have a remainder of 1
remainder = num % 2

# the statement (remainder == 1) resolves to TRUE (1) or FALSE(0) so this statement is redundant
# we can simplify to just if remainder because it will also resolve to either 1 or 0 (based on our num % 2 logic above) 
if remainder:
    print("Number is odd")
else:
    print("Number is even")

print("The nuber is", num)
