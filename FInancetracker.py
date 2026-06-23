def accounts():

    income=float(input("Enter your monthly income : "))
    housing=float(input("Enter your monthly rental expenses : "))
    grocery=float(input("Enter your monthly groceries expenses : "))
    travel=float(input("Enter your monthly travel expenses : "))
    utilities=float(input("Enter your monthly utilities : "))
    miscellaneous=float(input("Enter your monthly miscellaneous expense : "))
    investments=float(input("Enter your monthly investments : "))
    
    tracker={"Income":income,"Rent":housing,
             "Grocery":grocery,"Travel":travel,"Utilities":utilities,"Miscellaneous":miscellaneous,"Investments":investments,}
    extra_total=0
    extras=input("Enter 'Yes' if you have extra expenses : ")
    if extras.lower()=="yes":
     n=int(input("Enter the number of extra expeditures of the month "))

     for i in range(n):
           
        keys=input("Enter your extra expenditure-title of the month : ")
        values=float(input("Enter your expense : "))
        tracker.update({keys:values})
    
        extra_total += values

    savings=(income)-(housing+grocery+travel+utilities+miscellaneous+investments+extra_total)
    tracker.update({"Savings":savings})
    for key,value in tracker.items():
     if key=="Savings":
        print(f"Your savings for this month is {value}")
     else:
       
      print(f"You have spended {value} in {key}")
    return tracker 
Datas=accounts() 
def comparisons(Datas):
    sorted_data = sorted(Datas.items(), key=lambda x: x[1], reverse=True)
    
    labels = ["highest", "second highest", "third highest", "fourth highest", "fifth highest"]
    
    for i in range(min(5, len(sorted_data))):
        key, value = sorted_data[i]
        print(f"Your {labels[i]} expense is {key}, amounting to {value}")

comparisons(Datas)
