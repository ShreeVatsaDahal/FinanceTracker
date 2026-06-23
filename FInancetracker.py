import streamlit as st

st.title("Monthly Expense Tracker")

def accounts():
    income = st.number_input("Enter your monthly income : ", min_value=0.0, step=100.0, key="income")
    housing = st.number_input("Enter your monthly rental expenses : ", min_value=0.0, step=100.0, key="housing")
    grocery = st.number_input("Enter your monthly groceries expenses : ", min_value=0.0, step=100.0, key="grocery")
    travel = st.number_input("Enter your monthly travel expenses : ", min_value=0.0, step=100.0, key="travel")
    utilities = st.number_input("Enter your monthly utilities : ", min_value=0.0, step=100.0, key="utilities")
    miscellaneous = st.number_input("Enter your monthly miscellaneous expense : ", min_value=0.0, step=100.0, key="miscellaneous")
    investments = st.number_input("Enter your monthly investments : ", min_value=0.0, step=100.0, key="investments")

    tracker = {"Income": income, "Rent": housing,
               "Grocery": grocery, "Travel": travel, "Utilities": utilities,
               "Miscellaneous": miscellaneous, "Investments": investments}

    extra_total = 0
    extras = st.radio("Enter 'Yes' if you have extra expenses : ", ("No", "Yes"), key="extras")

    if extras.lower() == "yes":
        n = st.number_input("Enter the number of extra expeditures of the month", min_value=1, step=1, key="n")
        n = int(n)

        for i in range(n):
            keys = st.text_input(f"Enter your extra expenditure-title of the month #{i+1} : ", key=f"keys_{i}")
            values = st.number_input(f"Enter your expense #{i+1} : ", min_value=0.0, step=100.0, key=f"values_{i}")
            tracker.update({keys: values})
            extra_total += values

    savings = (income) - (housing + grocery + travel + utilities + miscellaneous + investments + extra_total)
    tracker.update({"Savings": savings})

    for key, value in tracker.items():
        if key == "Savings":
            st.write(f"Your savings for this month is {value}")
        elif key=="Income":
            st.write(f"Your Income for this month is {value}")
        else:
            st.write(f"You have spended {value} in {key}")

    return tracker

def comparisons(Datas):
    expenses_only = {k: v for k, v in Datas.items() if k not in ("Income", "Savings")}
    sorted_data = sorted(expenses_only.items(), key=lambda x: x[1], reverse=True)

    labels = ["highest", "second highest", "third highest", "fourth highest", "fifth highest"]

    for i in range(min(5, len(sorted_data))):
        key, value = sorted_data[i]
        st.write(f"Your {labels[i]} expense is {key}, amounting to {value}")


Datas = accounts()
comparisons(Datas)