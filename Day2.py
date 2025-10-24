# print("Ahmed",21)

# print("Hello, World!")

# print(5,10,15,sep=" ")

# print("Python is fun !")

# print("""Hello, this is a family park""")
# print("2025-10-11")
# print('A','B','C','D',sep='-',end='! \n')
# print(1,2,3,sep='\n')


# x="Ahmed"
# y="Ali"
# print(x+" "+y)


# x=input("Enter your name: ")
# y=int(input("Enter your age: "))
# print("Hello "+x+" your age is "+str(y))


# x=int(input("Enter first number: "))
# y=int(input("Enter second number: "))
# operator=input("Enter operator (+,-,*,/,**): ")

# if operator=="+":
#     print(x+y)
# elif operator=="-":
#     print(x-y)
# elif operator=="*":
#     print(x*y)
# elif operator=="/":
#     print(x/y)
# elif operator=="**":
#     print(x**y)
# else:
#     print("Invalid operator")



print("Hello, Sir \n How are u today ?!")

x= input(": ")
print("what's your name ?")
y = input(": ")
print("what do u want?!")
z= input(": ")
print("small or medium or large")
c=input(": ")

if c=="small":
    price=30
    ex=input("do u want extra shot ? yes or no: ")
    if ex=="yes":
        price+=10
        print("OK sir, your order cost is"+" "+str(price))
    else:
        print("OK sir, your order cost is"+" "+str(price))

elif c=="medium":
    price=40
    ex=input("do u want extra shot ? yes or no: ")
    if ex=="yes":
        price+=10
        print("OK sir, your order cost is"+" "+str(price))
    else:
        print("OK sir, your order cost is"+" "+str(price))
        
elif c=="large":
    price=50 
    ex=input("do u want extra shot ? yes or no: ")
    if ex=="yes":
        price+=10
        print("OK sir, your order cost is"+" "+str(price))
    else:
        print("OK sir, your order cost is"+" "+str(price))
        
else:
    print("not exist yet")
    print("thank u sir, plz try again")


