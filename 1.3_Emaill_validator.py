'''
Task:Email Validator
Develop a python function that validates whether a given string is a valid email
address. Implement checks for the format, including the precense of an "@" symbol and
a domain name'''
import re

def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

#Taking input from the user
email_input = input("Enter an email address:")

if is_valid_email(email_input):
    print("Valid email address")
else:
    print("Invalid email address")