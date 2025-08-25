#Write a program to swap two numbers without using third variable
num1=int(input("Enter Number 1: ")) #10
num2=int(input("Enter Number 2: ")) #20
print("Before Swapping Number 1 ",num1)
print("Before Swapping Number 2 ",num2)
num1=num1+num2
num2=num1-num2
num1=num1-num2
print("After Swapping Number 1 ",num1)
print("After Swapping Number 2 ",num2)