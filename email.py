import re

# Ask user for file name
file_name = input("Enter file name: ")

# Open and read file
with open(file_name, "r") as file: file_name='sample'
    text = file.read()

# Simple email regex pattern
emails = re.findall(r'\S+@\S+\.\S+', text)

# Print results
print("Email addresses found:")
for email in emails:
    print(email)
