def tracker():
    tracker={"Income":income,"Rent":housing,
             "Grocery":grocery,"Travel":travel,"Utilities":utilities,"Miscellaneous":miscellaneous,"Investments":investments,"Savings":savings}
    income=float(input("Enter your monthly income"))
    housing=float(input("Enter your monthly rental expenses"))
    grocery=float(input("Enter your monthly groceries expenses"))
    travel=float(input("Enter your monthly travel expenses"))
    utilities=float(input("Enter your monthly utilities"))
    miscellaneous=float(input("Enter your monthly miscellaneous expense"))
    investments=float(input("Enter your monthly investments"))
    savings=(income)-(housing+grocery+travel+utilities+miscellaneous+investments)

    