# + - * / are all arithmic oporators 
# > < >= <= == are all comparison oporators
# == equality oporator and it returns True if both values are the same and False otherwise
# >= gte oporator and it returns True if the value on the left is gt or equal to the value on the right


# input() always returns a string
#we need to type-cast or string to an integer for the comparison oporator >= to work
#for now just think of int() as a function that converts yout string to an integer 
grade = float(input("What's your grade or Guess the secret number? "))  

secretNum = 67

if grade == 67:
    print("Ahhhhhh 67676767676767")

elif grade >= 100: # exit condition - when do you stop your program?
    print("Beast Mode.")
elif grade >= 90: # only runs if the previous condition is False
    print("A Game.")
elif grade >= 80: # only runs if the previous condition is False
    print("Beta Ohio")
elif grade >= 70: # only runs if the previous condition is False
    print("Okey dokey")
elif grade < 70: # only runs if the previous condition is False
    print("Keep Trying")