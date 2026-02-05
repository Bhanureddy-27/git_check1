#Assign 2
#Create a function called check_even_odd()
#It should take one parameter called 'number'
#It will print 'Even' if the number is even, if not print 'Odd'

def check_even_odd(num):
    if num % 3 == 0:
        print("Even")
    else:
        print("Odd")
a = int(input("Enter a New number for my wished Number:"))

check_even_odd(a)