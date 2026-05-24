NAME=input("Enter your name : ")
print("HELLO "+NAME)
food=[{"food_name":"Apple","Category":"fruit","Taste_Type":"sweet","Healthy":"healthy"},
{"food_name":"Banana","Category":"Fruit","Taste_Type":"Sweet","Healthy":"healthy"},
{"food_name":"Broccoli","Category":"vegetable","Taste_Type":"salty","Healthy":"healthy"},
{"food_name":"Grilled Chicken","Category":"	Protein","Taste_Type":"Salty","Healthy":"healthy"},
{"food_name":"Burger","Category":"Fast Food","Taste_Type":"Salty","Healthy":"unhealthy"},
{"food_name":"Donut","Category":"Dessert","Taste_Type":"Sweet","Healthy":"unhealthy"},
]
while True:
    choise=input("Enter recomend snack(1) or (2)  Quite")
    if choise=="1":
        Category1=input("Enter the category : ").lower()
        Taste_Type1=input("Enter the Taste Type :  ").lower()
        healthy1=input("Enter healthy or unhealthy : ").lower()
        found=False
        for s in food:
            if  s["Category"].lower()==Category1 and s['Taste_Type'].lower() ==Taste_Type1 and  s["Healthy"].lower()==healthy1:
                print(f"Try: {s["food_name"]}")
                found=True
                break
        if not found:
                print("No Snack Found!")
    elif choise=="2":
        print("goood bye")
        break
        
    else:
        print("Invalid choice.")              
                                   
                
        
        
   
   

  