import re
with open("samplee.txt","r") as file:
    text =file.read()
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
emails=re.findall(email_pattern,text)
print("email address found")
for i in emails:
    print(i)
