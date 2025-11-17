#Write a program to create a quiz related to multiple fruits using object-oriented programming in Python. Create a class that consists of - 1. a constructor with a dictionary of fruits and respective colours 2. a function to execute the quiz. Here, the fruit will be chosen at random from the dictionary. Then ask the user to enter the colour of that fruit. Evaluate the answer and display the result accordingly.
import random

class fruits:
    def __init__(self):
        self.fruit = {"apple":"red","orange":"orange","pear":"green","banana":"yellow"}
    def executor(self):
        while True:
            f,c = random.choice(list(self.fruit.items()))
            print("What is the colour of",f)
            answer = input()
            if answer.lower() == c:
                print("Well done")
            else:
                print("Wrong answer")
            option = int(input("Enter 0 to continue or press 1 to end: "))
            if option:
                break
print("Welcome to the fruits quiz:")
o = fruits()
o.executor()