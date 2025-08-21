'''HERE IS MY SIMPLE EXPENSE TRACKER'''

import json
from datetime import datetime

income = 0
json_file = r"expense_tracker\expenses.json"

def menu():
    while True:
        inp = input("Type 'add' to add an expense, type 'delete' to delete an expense or type 'show' to watch the expenses of this month")
        if inp.lower() == "add":
            return "1"
        elif inp.lower() == "delete":
            return "2"
        elif inp.lower() == "show":
            return "3"
        else:
            print("Type a valid option!")
            continue

def add():
    data = []
    last_id = 0

    try:
        with open(json_file, "r") as fh:
            data = json.load(fh)
        last_id = data[-1].get("id", 0)
    except:
        print("The file does not exist yet")


    exp_type = input("Add the type of the expense -> ")
    expense = input("Add your expense here -> ")
    exp_value = input("Add the expense's value -> ")
    exp_date = str(datetime.now().date())

    data.append({
        "id":(last_id+1),
        "type":exp_type,
        "expense":expense,
        "value":exp_value,
        "date":exp_date
    })

    with open(json_file, "w") as fhand:
        json.dump(data,fhand,indent=4)

def delete():
    new_data = []
    data = []
    try:
        with open(json_file, "r") as fh:
            data = json.load(fh)
    except:
        print("The file does not exists!")
    
    id_list = []

    for item in data:
        id_list.append(item.get("id"))
        
    while True:
        del_id = input("Type the expense id that you want to delete: ")
        try:
            del_int = int(del_id)
            if del_int not in id_list:
                print("Type an existing id!")
                continue
            else:
                break
        except:
            print("Type a valid id number!")
            continue
    
    for i in data:
        if i.get("id") != del_int:
            new_data.append(i)
    
    with open(json_file, "w") as fhand:
        json.dump(new_data, fhand, indent=4)

def show():
    global income
    while True: 
        if income == 0:
            pre_income = input("Type your income so we can calculate if you are over or under your budget: ")
            try:
                income = int(pre_income)
                break
            except:
                print("Enter a valid income value!")

    while True:       
        month = input("Type the number of the month you want to check: ")
        year = input("Type the year of the month you want to check: ")
        try: 
            int_month = int(month)
            int_year = int(year)
            break
        except:
            print("Type a valid month number!")
            continue
    
    with open(json_file, "r") as fhand:
        data = json.load(fhand)
    
    wanted_data = []
    wanted_cost = 0
    for i in data:
        date = i.get("date")
        date_lst = date.split("-")
        if int(date_lst[0]) == int_year and int(date_lst[1]) == int_month:
            wanted_data.append(i)
            wanted_cost += int(i.get("value"))
    
    print(f"The expenses for {month}-{year} are: {wanted_cost}$")
    cost_dif = income - wanted_cost
    if cost_dif < 0:
        print(f"You spended {-cost_dif}$ more than you made that month!")
    elif cost_dif > 0:
        print(f"You managed to save {cost_dif}$ that month!")
    print("Expenses:")
    for i in wanted_data:
        print(i)
        
        


def main():
    print("Welcome to the Expenses Tracker!")
    global income

    while True:
        menu_opt = menu()

        if menu_opt == "1":
            add()
        elif menu_opt == "2":
           delete()
        elif menu_opt == "3":
            show()

main()