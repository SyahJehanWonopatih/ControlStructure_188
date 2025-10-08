a = float (input("enter a number: "))
b = float (input("enter second number: "))
c = float (input("enter third number: "))
if a > b and a > c:
    largest = a
elif b > a and b > c:
    largest = b
elif c > a and c > b:
    largest = c
else:
    largest = print("all numbers are equal")

print("the largest number is", largest)