import json
import os
import time


expenseList = []
priceList = []
selectedNum = 0




def totalPrice():
    print(f"List of expenses: {expenseList} \nList of prices: {priceList}")
    price = 0
    for i in priceList:
        price += i
    return price




def clearExpenseList():
    priceList.clear()
    expenseList.clear()




def checkForPaidExpenses():
    print("Checking for any paid expenses... ")
    time.sleep(2)
    count = 0
    paidExpenseExists = False
    for i in (priceList):
        if(i == 0.0):
            print(f"Successfully removed paid expense(s): {expenseList[count]}")
            del priceList[count]
            del expenseList[count]
            paidExpenseExists = True
        count += 1
    if (not paidExpenseExists):
        print("No paid expenses found")





if os.path.exists("expenses.json"):
    print("Welcome Back \n")
    time.sleep(2)
    with open("expenses.json", "r") as f:
        data = json.load(f)
        expenseList = data.get("expenses", [])
        priceList = data.get("prices", [])
        print("Previous expenses loaded successfully!")
    f.close()
else:
    print("No saved data found. Starting clean")

time.sleep(2)
while selectedNum != 6:
    print("\nPress \"1\" to create a new expense.")
    print("Press \"2\" to view remaining balance on all expenses. ")
    print("Press \"3\" to make a payment on an expense. ")
    print("Press \"4\" to pay off all expenses. ")
    print("Press \"5\" to edit the name of an expense. ")
    selectedNum = int(input("Press \"6\" to save and exit. \n"))


    if(selectedNum == 1):
        numberOfExpenses = int(input("How many expenses would you like to create? \n"))
        for i in range (numberOfExpenses):
            expenseList.append(str(input(f"Please provide the name of the expense number {i+1}. \n")))
            nameOfLastExpense = expenseList[len(expenseList)-1]
            uneditedPrice = (float(input(f"Please provide the price of the expense \"{nameOfLastExpense}\" \n")))
            editedPrice = round(uneditedPrice, 2)
            priceList.append(editedPrice)
        

    elif(selectedNum == 2):
        print(f"The total price for everything is: ${totalPrice()}")
    
    
    elif(selectedNum == 3):
        print(expenseList)
        selectedListNum = int(input("Please provide the number of the expense you would like to edit. Index is starting at \"1\": \n"))
        expenseSelected = expenseList[selectedListNum - 1]
        expenseSelectedPrice = priceList[selectedListNum - 1]
        amountPaying = float(input(f"Please enter a amount to pay towards your current price of: {expenseSelectedPrice} \n"))
        if(amountPaying > expenseSelectedPrice):
            while amountPaying > expenseSelectedPrice:
                print("Error please try again.")
                amountPaying = float(input(f"Please enter a amount to pay towards your current price of: {expenseSelectedPrice} \n"))
        amountAfterPaying = round(expenseSelectedPrice - amountPaying, 2)
        print(f"Your new updated price is: {amountAfterPaying}. Payment is complete.")
        priceList[selectedListNum - 1] = amountAfterPaying
        

    elif(selectedNum == 4):
        print(f"The total price you will be paying is ${totalPrice()}, new balance is: $0. Payment is complete")
        clearExpenseList()

    
    elif(selectedNum == 5):
        print("\nPress \"1\" to edit only the name of an expense. ")
        print("Press \"2\" to edit only the price of an expense. ")
        editNum = int(input("Press \"3\" to edit both price and name of an expense. \n"))
        
        if(editNum >=1 or editNum <=3):
            if(editNum == 1):
                print(expenseList)
                expenseNameChange = int(input("What expense would you like to change the name for? Please provide a number. Index is starting at \"1\": \n "))
                oldName = expenseList[expenseNameChange - 1]
                newName = str(input(f"Please provide the new name to replace the expense \"{oldName}\" \n"))
                expenseList[expenseNameChange - 1] = newName
                print((f"{oldName} is now changed to {newName} with a price of ${priceList[expenseNameChange - 1]}."))
            elif(editNum == 2):
                print(expenseList)
                newPriceNumber = int(input(f"What expense would you like to change the new price of? Index is starting at \"1\":\n"))
                oldPrice = priceList[newPriceNumber - 1]
                newPrice = float(input(f"Please enter the new price for {expenseList[newPriceNumber - 1]}. The current price is: ${oldPrice}\n"))
                priceList[newPriceNumber - 1] = newPrice
                print((f"{expenseList[newPriceNumber - 1]} is now changed from ${oldPrice} with a new price of ${newPrice}."))
            else:
                print(expenseList)
                expenseNameChange2 = int(input("What expense would you like to change the name for? Please provide a number. Index is starting at \"1\": \n "))
                oldName2 = expenseList[expenseNameChange2 - 1]
                oldPrice2 = priceList[expenseNameChange2 - 1]
                newName2 = str(input(f"Please provide the new name to replace the expense \"{oldName2}\" \n"))
                newPrice2 = float(input(f"Please enter the price for new expense: {newName2}. The current price is: ${oldPrice2}\n"))
                priceList[expenseNameChange2 - 1] = newPrice2
                expenseList[expenseNameChange2 - 1] = newName2
                print((f"{oldName2} is now changed to {newName2} with a price change from ${oldPrice2} to a new price of ${newPrice2}."))
                

checkForPaidExpenses()
with open("expenses.json", "w") as f:
    json.dump({"expenses": expenseList, "prices": priceList}, f)
f.close()


print("\nSee you next time!")