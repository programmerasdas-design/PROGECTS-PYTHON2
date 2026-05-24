print("1 :add tasks in do_to list , 2 replace data by data  , 3 delete  task from to_do list   " )
name=input("Enter your name : ")
answer=input("Enter your answer : ")
if answer=="1":
    to_do_list=[""]
    to_do_list[0]=input("ENTER THE  first TASK  : ")
    print(to_do_list)
    to_do_list.append(input("ENTER THE seconed  TASK   : "))
    print(to_do_list)
    print("DO YOU WANT ADD TASK AGAIN ")
    ANSWER=input("").upper()
    if ANSWER=="YES":
     to_do_list.append(input("ENTER THE  thired TASK   : "))
     print(to_do_list)
     print("DO YOU WANT ADD TASK AGAIN ")
     ANSWER=input("").upper()
     if ANSWER=="YES":
          to_do_list.append(input("ENTER THE fourth TASK   : "))
          print(to_do_list)
          print("DO YOU WANT ADD TASK AGAIN ")
          ANSWER=input("").upper()
          if ANSWER=="YES":
              to_do_list.append(input("ENTER THE fifth TASK    : "))
              print(to_do_list)
              print("THANK YOU "","+name)
              print("2 replace data by data " )
              print("3 delete  task from to_do list "  )
              ANSWER=input("Enter your option ")
          if ANSWER=="2":
               print("DO YOU WANT REPLACE THE FIRST VALUE")
               AnSwer=input("").upper()  
               if AnSwer=="YES":
                   to_do_list[0]=input("Enter the first value : ")
                   print(to_do_list) 
               elif AnSwer=="NO": 
                    print("DO YOU WANT REPLACE THE SECONED VALUE ? : ")
                    AnSwer1=input("").upper()
                    if AnSwer1=="YES":
                     to_do_list[1]=input("Enter the seconed value : ")
                     print(to_do_list) 
                     toooo=input("DO you want edit the to_do list : ").lower()
                     if toooo=="yes":
                        to_do_list[2]=input("Enter the thired  value : ")
                        print(to_do_list)
                        print("DO YOU WANT REPLACE THE fourth VALUE ? : ")
                        tooooooooooooooooooo=input("").lower()
                        if tooooooooooooooooooo=="yes":
                            to_do_list[3]=input("Enter the fourth value : ")
                            print(to_do_list) 
                        elif tooooooooooooooooooo=="no":
                            print("DO YOU WANT REPLACE THE fifth VALUE ? : ")
                            aaaaaaaaaaa=input(" ").lower()
                            if aaaaaaaaaaa=="yes":
                                 to_do_list[4]=input("Enter the fifth value : ")
                                 print(to_do_list) 
                                 print("THANK YOU : " + name)
                                
                                
                 
                    
                    
                    
                                      
                  
            
                           
              
          
          
         
     
     
     
     
        
     