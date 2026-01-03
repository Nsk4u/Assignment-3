"""             Assignment 3:

Task 1: Calculate Factorial Using a Function
Problem Statement: Write a Python program that:
1. Defines a function named factorial that takes a number as an argument
and calculates its factorial using a loop or recursion.
2. Returns the calculated factorial.
3. Calls the function with a sample number and prints the output.
"""
#solution
#Using recursive
def factorial(num1):
    if num1 == 1 or num1 == 0:
        return 1
    else:
        return  num1 * factorial(num1 - 1)

a = int(input("Enter a number: "))
print(f"The factorial of {a} is: {factorial(a)}")

