def is_palindrome(text):
    """First we will remove the spaces and will convert the word/phrase 
    into lowercase to maintain uniformity"""
    cleaned = ''.join(text.lower().split())
    return cleaned == cleaned[::-1]

#Taking input from user
user_input = input("Enter a word or phrase:")
if is_palindrome(user_input):
    print("It is a palindrome")
else:
    print ("It is not a palindrome")