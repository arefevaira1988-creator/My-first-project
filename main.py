import random
symboles = '+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
password_lenghts = int(input('What is the lenghts of password?'))
password = ''
for i in range (password_lenghts):
    password += random.choice(symboles)

print(password)
