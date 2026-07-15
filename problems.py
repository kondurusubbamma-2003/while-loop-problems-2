#1.Print all numbers from 1 to 100 using a while loop
start=1
n=100
while start<=n:
    print(start)
    start+=1
#2.Simulate a fan regulator by printing the numbers from 1 to 5 and then back to 1 using a while loop.
import time
start=1
n=5
while start<=n:
    print(start)
    time.sleep(1)
    start+=1
#3.Print all even numbers from 1 to 100 using a while loop.
start=1
n=100
while start<=n:
    if start%2==0:
        print(start)
    start+=1
#4.Print all odd numbers from 1 to 100 using a while loop.
start=1
n=100
while start<=n:
    if start%2==1:
        print(start)
    start+=1
#5.Write a program to find the sum of numbers from 1 to n (where n is a user-inputted number) using a while loop
start=1
n=int(input("enter a number:"))
sum=0
while start<=n:
    sum+=start
    start+=1
print(sum)
#6.Calculate the factorial of a given number using a while loop
num = int(input("Enter a number: "))

factorial = 1
i = 1

if num < 0:
    print("Factorial does not exist for negative numbers.")
else:
    while i <= num:
        factorial *= i
        i += 1
    print("Factorial of", num, "is", factorial)
#7.Reverse a given number using a while loop
n=123
rev=0
while n>0:
    digit =n % 10
    n=n//10
    rev=rev*10+digit
print(rev)
#8.Check whether a given number is a palindrome or not using a while loop
n = int(input("Enter a number: "))
temp = n
rev = 0

while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

if temp == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
#9.Count the number of digits in a given number using a while loop.
n = 1234
count = 0

while n > 0:
    count += 1
    n = n // 10

print(count)
#10.Find the sum of the digits of a given number in Python using a while loop.
n = 1234
sum_digit = 0

while n > 0:
    digit = n % 10
    sum_digit += digit
    n = n // 10

print(sum_digit)



