name=input("Enter your name : ")
while name=="":
    name=input("Enter your name : ")
    
age=int(input("Enter your age : "))
while age<=0:
    age=int(input("Enter your age : "))
country=input("Enter your name country : ")
while country=="":
   country=input("Enter your name country : ")
   
print(f"HELLO : {name}" )   
print(f"your age  : {age}")
print(f"woooooooooow : i like {country} veryyyyyyy")
print("1 : programme 1  calculator " )
print("Enter addation (+) or subtraction (-) or multiplication (*) or division returns a float number (/) or division  returns a  integer  number (//) or remainder (%)   ")
answer=input("Enter your option : ")
if answer=="+":
   num1=int(input("Enter the first number : "))
   num2=int(input("Enter the seconed number :  "))  
   print(num1+num2)  
elif answer=="-":
    num1=int(input("Enter the first number : "))
    num2=int(input("Enter the seconed number :  "))  
    print(num1-num2)   
elif answer=="*":
    num1=int(input("Enter the first number : "))
    num2=int(input("Enter the seconed number :  "))  
    print(num1*num2) 
elif answer=="//":
    num1=int(input("Enter the first number : "))
    num2=int(input("Enter the seconed number :  "))  
    print(num1//num2)
elif answer=="/":
    num1=int(input("Enter the first number : "))
    num2=int(input("Enter the seconed number :  "))  
    print(num1/num2)   
elif answer=="%":
    num1=int(input("Enter the first number : "))
    num2=int(input("Enter the seconed number :  "))  
    print(num1%num2)          
        
    
        
    

    
    
    
        
    