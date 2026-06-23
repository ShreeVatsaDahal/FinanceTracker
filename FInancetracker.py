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
       
     print(key,value)
    return tracker
accounts()    

def comparisons():
  pass
