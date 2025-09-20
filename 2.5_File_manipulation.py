#Task:File Manipulation
from collections import Counter

def count_words_in_file(filename):
    try:
        with open(filename, 'r')as file:
            text = file.read().lower()

        #Remove punctuation and split into words
        words = ''.join(char if char.isalnum() or char.isspace() else '' for char in text).split()

        word_counts = Counter(words)

        #Display the result in alphabetical order
        print(f"\n Word Count from '{filename}': \n")
        for word in sorted(word_counts):
            print(f"{word}: {word_counts[word]}")

    except FileNotFoundError:
        print("File not found. Please check the filename and try again.")
    except Exception as e:
        print("An error occured.", e)

#Prompt user for the file name
file_name = input("Enter the name of the text file(e.g.:sample.txt):")
count_words_in_file(file_name)
