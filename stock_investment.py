print("Welcome User..Calculate your investement on stock.")

stock_names={
    "Apple":120,
    "Google":420,
    "Tesla":500,
    "Amazon":350,
    "Instagram":490,
    "Netflix":260,
    "Microsoft":490
}

total_investment=0

while True:
    stock=input("enter Stock name (or Done to exit):").capitalize()
    
    if stock == "Done":
        break
    if stock in stock_names:
            quentity=int(input("enter quentity:"))
            stock_value= stock_names[stock]
            Investment=stock_value*quentity
            total_investment +=Investment
            print("Your Investment of",stock,"is",Investment)
    else:
            print("Invalid Stock Name..")   
            
print("Total Investment value =",total_investment)            
        