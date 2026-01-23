#The first program that every programmer has traditionally learned is called "Hello World".  The purpose is to display the words "Hello World" on the screen. In Python, this is very simple:

print("Hello World!")

'''
Note the use of the lower-case 'p', the round parentheses, and the quotes.  
You can run this program by running the command

python hello.py

from the Terminal window, or by telling your IDE to run it.

What’s happening here?
print() is a built-in Python function.
It displays text on the screen.
The text goes inside quotes -- You can change the text:
'''

print("Good morning!")

'''
View the documentation for the print function here:
https://docs.python.org/3/library/functions.html#print

You will notice that we can add other parameters to this:
sep creates a character that separates different bits of text, 
end will be printed out at the end of all the lines of text
'''

print("To be or not to be","that is the question", sep=", ", end=".")

'''In this example we have two text strings (that are separated by commas).
However we also use a comma and a space as a different separator.
Finally, end="." places a period at the end.
