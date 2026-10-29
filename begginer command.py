print("Hello, World!")
#a=input("Enter your name: ") taking input from user
#string operations
name = "Alice"
concatenated_string = "Hello, " + name + "!"
formatted_string = f"Hello, {name}!"
print(concatenated_string)
print(formatted_string)
d=name[2]
f=name[1:4]
print(d)
print(f)
print(len(name))
print(name.upper())
print(name.lower())
print(name.find("l"))
print(name.replace("A", "E"))
print("A" in name)
print(name.title())
text = "hello world"
print(text.title())  # Output: "Hello World"

# Handles numbers and symbols as separators
text2 = "python3_programming"
print(text2.title()) # Output: "Python3 Programming"  
#mathametical operater
a=11
b=2
print(a+b) #sum
print(a-b) #difference
print(a*b) #product
print(a/b) #division
print(a%b) #modulus
print(a**b) #exponentiation
print(a//b) #greatest integer of the quotient
x=6
y=4
z=9
q=2
p=4
x+=3 #means add 3 to x and then assign the result back to x or(x=x+3)
y-=3 #means subtract 3 from y and then assign the result back to y or(y=y-3)
z*=3 #means multiply 3 to z and then assign the result back to  or(z=z*3)
q/=3 #means divide 3 to q and then assign the result back to q or(q=q/3)
p%=3 #means take modulus 3 to p and then assign the result back to p or(p=p%3)
print(x)
print(y)
print(z)
print(q)
print(p)
x=6
y=8
z=3
x**=y #means raise x to the power of y and then assign the result back to x or(x=x**y)
y//=z #means divide y by z and then assign the greatest integer of the quotient back to y or(y=y//z)
print(x)
print(y)
'''operation order or precedence
Parentheses ()
Exponentiation **
Unary +x, -x, ~x
Multiplicative *, /, //, %
Additive +, -
Bitwise Shifts <<, >>
Bitwise AND &
Bitwise XOR ^
Bitwise OR |
Comparisons in, not in, is, is not, <, <=, >, >=, !=, ==
Logical NOT not
Logical AND and
Logical OR or'''
#float 
x=3.14
print(round(x)) #rounds to the nearest integer
print(round(x, 1)) #rounds to one decimal place
print(abs(-x)) #returns the absolute value of a number
#for complex calculations, you can import maths
#conditional statements if, elif, else
age=int(input("Enter your age: "))
if age < 18:
    print("You are a minor.")
elif age < 65:  
    print("You are an adult.")
else:
    print("You are a senior citizen.")
#random library
import random as rn
no=rn.randint(1,100) #generates a random integer between 1 and 100
np=rn.randrange(1,4,2) #generates a random odd integer between 1 and 100 leaving gap of 2
print(np)