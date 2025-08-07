import json
from collections import defaultdict

expense_list=[]
#making a func. to store data(expense_list) on json file(expense.json) using "json.dump"!!
def save_expense():
    with open("expense.json","w") as file:
        json.dump(expense_list,file)

#making a func. to take out that same data as python format (list,dict etc.) from json file!!
def load_expense():
    global expense_list
    try:
        with open("expense.json","r") as file:
            expense_list= json.load(file)
    except FileNotFoundError:
        expense_list=[]
#calling load func. so that all previously saved expenses are loaded from the file before user start interacting with app!!
load_expense()

#using main function to ensure that this block will only run if executed directly!!
if __name__=="__main__":
    print("💹!!WELCOME TO EXPENSE TRACKER!!💹")
    while True:
        print("What would you like to choose?")
        print("1. Add Expense")
        print("2. View Expense")
        print("3. Delete/Edit Expense")
        print("4. Sum/Summary of Expense")
        print("5. Exit")
        choose_=int(input("Enter your choice(1-6):"))

        if (choose_==1):
            #making a separate func. to add expense to make code granular!!
            def add_expense():
                expense_=None
                try:
                    expense_=int(input("Enter the expense you want to add:",).replace("₹","").replace("/-","").strip())
                    #used replace to avoid ValueError
            
                except ValueError:
                    print("Please enter only numbers as amount without symbols❌")
                purpose=input("Enter the item you spent on:")
                spent_on=input("Enter paid_on date(YYYY-MM-DD):",)
                category=input("Enter category(like Study,Health,Personal etc.):",).lower()
                expense_list.append({
                           "expense":expense_,
                           "paid_on": spent_on,
                           "category":category,
                           "item":purpose,
                           })
                save_expense()
            add_expense()    
            print('Expense added!!')
        elif (choose_==2):
            print("\nYour Expenses:",)
            print("Date\t\tCategory\tItem\t\tAmount")
            print("_"*100)
            #using format function to get a nice table like output!!
            for expense in expense_list:
                print("{:<15}{:<15}{:<15}{:>8}".format(expense["paid_on"],expense["category"],expense["item"],expense["expense"]))
        
        elif (choose_==3):
            print("What would you like to choose?")
            print("1. Delete Expense")
            print("2. Edit Expense")
            del_edit=int(input("Enter your choice(1-2):"))
            if (del_edit==1):
                if (len(expense_list)==0):
                    print("No expense to delete❌")
                else:
                    print("Which expense would you like to delete?")
                    print("Your expense:")
                    for i,t in enumerate (expense_list,start=1):
                        print(f"{i}.{t}")
                    n=int(input('Enter the no.:'))
                    save_expense()
                    if (1<=n<=len(expense_list)):
                        expense_list.pop(n-1)#list_name.pop() removes the element you want to!!
                        print("Expense deleted!!")
                    else:
                        print("Invalid number entered...")
            elif(del_edit==2):
                load_expense()
                if (len(expense_list)==0):
                    print("No Expense to Edit❌")
                else:
                    print("Which expense would you like to Edit?")
                    print("Your expense:")
                    for i,t in enumerate (expense_list,start=1):
                        print(f"{i}.{t}")
                    no=int(input('Enter the no.:'))
                if(1<=no<=len(expense_list)):
                    print("You selected:",expense_list[no-1])
                    cate_=input('Enter the field you want to update:')
                    if cate_=="expense":
                        new_e=float(input("Enter new ammount:"))
                        expense_list[no-1]["expense"]=new_e
                        print("✅Expense updated successfully!!")
                    elif cate_=="item":
                        new_p=input("Enter new item:")
                        expense_list[no-1]["item"]=new_p
                        print("✅Expense updated successfully!!")
                    elif cate_=="category":
                        new_c=input("Enter new category:")
                        expense_list[no-1]["category"]=new_c
                        print("✅Expense updated successfully!!")
                    elif cate_=="paid_on":
                        new_d=input('Enter new date:')
                        expense_list[no-1]["paid_on"]=new_d
                        print("✅Expense updated successfully!!")
                    else:
                        print("Invalid field!!")
                else:
                    print("Invalid Index!!")
                save_expense()

        elif (choose_==4):
            load_expense()
            category_totals=defaultdict(float)
            #A defaultdict is like a normal dict, But it automatically creates a defaut value for a key that does'nt exist...
        
            for expense in expense_list:
                category=expense["category"]
                amount=float(expense["expense"])
                date=expense["paid_on"]
                thing=expense["item"]
                category_totals[category]+=amount
            #used .items() to go through key-value pairs!!
            for category,expense in category_totals.items():    
                print(f"{category}:{expense}/-")
            total = sum(float(exp["expense"]) for exp in expense_list) 
            print(f"Amount spent:{total}/-")

        else:
            break


   
        
        

                




        


