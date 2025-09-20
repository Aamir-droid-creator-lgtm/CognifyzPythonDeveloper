"""
                                    Task:String Reversal
Create  a python function that takes an string  as input and returns the reverse of that string
"""
def reverse_string(input_str):
    return input_str[::-1]

#Example:-
user_input = input("Enter an string:")
reversed_str = reverse_string(user_input)
print("Reversed string:", reversed_str)

