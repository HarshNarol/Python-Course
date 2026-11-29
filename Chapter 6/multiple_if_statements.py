a = int(input("Enter your age: "))
# if statement no: 1
if(a%2 == 0):
    print("a is even.")

# if statement no: 2
if(a>=18):
    print("You are above the age of consent.")

elif(a<0):
    print("You have entered an invalid age.")

elif(a==0):
    print("You have entered 0 which is not a valid age.")    

else:
    print("You are below the age of consent.")