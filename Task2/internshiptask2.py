#initialize the expense
total = 0
#code must run repeatedly
while True:
#apply trial and error to handle incorrect input
    try:
        #ask user for new expense
        expense = int(input("Please add new Expense: "))
    except ValueError:
        print("Invalid number.Try Again")

    new_expense = expense
    print(f"Current expense is {new_expense}")
    #add new expense to previous input
    total += new_expense
    print(f"Total expense is {total}" )




