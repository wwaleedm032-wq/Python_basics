msg = "  Hello Python  "
print(msg.lower()) 
print(msg.upper())
print(msg.strip())
print(msg.replace("Python", "World"))
text = "Pakistan"
print(len(text))
msg = "I love Python"
print("Python" in msg)      
print("Java"  in msg) 
sentence = "Python is easy to learn"
words = sentence.split()
print("Total words:", len(words))
password = input("Enter password: ")

if len(password) >= 8:
    print("Strong password")
else:
    print("Weak password")   