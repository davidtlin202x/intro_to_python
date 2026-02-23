# Variable types

a = 10
b = 3.14
c = 7 + 2j
d = "abcd"
e = True

'''There are 5 basic "primitive" variable types in python:

int - whole numbers
float - deimals
complex - complex numbers
string - text
boolean - either True or False

You can check the type of a variable string using type()'''

print(type(a)) # returns <class 'int'>
print(type(b)) # returns <class 'float'>

'''Python automatically assigns variable types.  You can explicitly cast a variable to a different type:'''

float(6) # returns 6.0
int(3.14) # returns the whole number part of the float, 3
complex(1, 2) # assigns 1 to the real part and 2 to the imaginary part, returns (1+2j)
str(843) # converts a number to a string, returns '843'
int('843') # converts a string to an integer, returns 843

'''Common Mathematical Operators'''

print(6 + 8) # addition, returns 14
print(20 - 18) # subtraction, returns 2
print(4*5) # multiplicaiton, returns 20
print(10/2) # division, returns 5.0 - returns a float
print(10//2) # floor division - divides and rounds down to the nearest integer
print(11%4) # modulus - returns the remainder after division
print(2**3) # exponentiation - returns '2 to the power of 3', or 8

'''Python tends to follow order of operations. Example:'''
print(2 + 3*4) # returns 14
print((2+3)*4) # returns 20
