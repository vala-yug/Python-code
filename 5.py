#Implement a program to check if a number is prime or not

num = int(input("Enter a number: "))
is_prime = True

if(num > 1):
    for i in range(2, int(num**0.5) + 1):
        if (num % i) == 0:
            is_prime = False
            break
else:
    is_prime = False

if is_prime:
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")

# num=int(input("Enter a Number: "))
# isPrime=True
# for i in range(2,num):
#     if(num%i==0):
#         isPrime=False
#     else:
#         print("{0} is Prime Number".format(num))
#         break
