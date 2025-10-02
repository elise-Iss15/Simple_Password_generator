import random
letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers = '0123456789'
symbols = '!#$%&()*+'  
chars= letters + numbers + symbols

print("password:")
password = ""

for i in range(12):
    password += random.choice(chars)    
print(password)
input("Press Enter to exit")
